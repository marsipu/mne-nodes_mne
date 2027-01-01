"""Data for the nodes in the standard test of mne-nodes, from ``audit_data``.

The test runs all nodes in one pipeline::

    python -m mne_nodes.plugin_check --all-nodes

See ``mne_nodes.growing_pipeline`` for what it takes from this module.
"""

import inspect
import json
import os
import sys
import webbrowser
from collections.abc import Callable
from functools import cache
from importlib import import_module
from pathlib import Path
from shutil import copytree
from tempfile import mkdtemp
from typing import Any
from unittest.mock import MagicMock

import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
from audit_data import (  # noqa: E402
    EXTERNAL,
    FRESH,
    SUBJECT,
    DataPool,
    find_tiny_bids,
    node_values,
    receiver_key,
)
from run_function_node_audit import UNFITTED_METHODS, _copy  # noqa: E402

# Nodes like compare_fiff show their result in the browser.
webbrowser.open = webbrowser.open_new = webbrowser.open_new_tab = lambda *_, **__: True

SKIPPED = {**EXTERNAL, "fetch_fsaverage": "Downloads fsaverage."}
# Environment variable with the copy of the subjects, which the processes share
SUBJECTS_COPY = "MNE_NODES_MNE_SUBJECTS"
# A scaled subject without BEM and source space, which the node "scale_mri" creates
SCALED_FILES = "fsaverage_scaled_files"
# Data of the pool for inputs, instead of the values of "audit_data"
INPUTS = {
    # The input takes a list of labels, not the name of a parcellation.
    "Brain.add_annotation": {"annot": "labels"}
}
# Parameters replacing the values of "audit_data" in the pipeline
PARAMETERS = {
    # The epochs of the tiny dataset are too short for wavelets of 20 Hz.
    **dict.fromkeys(
        ("AverageTFR", "EpochsTFR", "Epochs.compute_tfr", "Evoked.compute_tfr"),
        {"freqs": [45.0, 55.0]},
    ),
    # "SourceSpaces.export_volume" writes a file of the same name.
    "VolSourceEstimate.save_as_volume": {"overwrite": True},
    **dict.fromkeys(
        ("scale_bem", "scale_labels", "scale_source_space"),
        {"subject_to": SCALED_FILES},
    ),
}
# Functions are saved as code.
FUNCTION_CODE = "import numpy as np\n\n\ndef function(data):\n    return np.abs(data)\n"


@cache
def _functions() -> dict[str, dict[str, Any]]:
    import mne_nodes_mne

    folder = Path(mne_nodes_mne.__file__).parent
    return json.loads((folder / "mne_functions_config.json").read_text("utf-8"))


@cache
def _pool() -> DataPool:
    dataset = find_tiny_bids()
    if SUBJECTS_COPY not in os.environ:
        # A copy, since nodes may write to it
        subjects_dir = Path(mkdtemp(prefix="mne-nodes-subjects-")) / "subjects"
        copytree(dataset / "derivatives" / "test-data" / "subjects", subjects_dir)
        os.environ[SUBJECTS_COPY] = str(subjects_dir)
    subjects_dir = Path(os.environ[SUBJECTS_COPY])
    os.environ["SUBJECTS_DIR"] = str(subjects_dir)
    return DataPool(dataset, subjects_dir)


@cache
def _from_pool(key: str) -> Callable[[], Any]:
    """Return a function that creates data of the pool."""
    return lambda: _copy(_pool().get(key))


def _receiver_key(node: str) -> str | None:
    """Return the key of the instance a method is called on."""
    name = _functions()[node].get("class_name")
    if not name or "." not in node:
        return None
    return receiver_key(node) or _pool().class_names.get(name.lower())


def _needs_fit(node: str) -> bool:
    """Whether a method is called on an estimator which was fitted before."""
    name, _, method = node.partition(".")
    return (
        bool(method)
        and method not in UNFITTED_METHODS
        and f"{name}.fit" in _functions()
        and _receiver_key(node) is None
    )


def _arguments(function: Callable, node: str) -> dict[str, Any]:
    """Return the values of the pool for the arguments of a function."""
    pool = _pool()
    values = node_values(node, pool, None)
    for name, parameter in inspect.signature(function).parameters.items():
        required = parameter.default is parameter.empty
        if name not in values and name in pool and (required or name == "y"):
            values[name] = pool.get(name)
    return values


@cache
def _fitted(name: str) -> Any:
    """Return an estimator of a class, fitted like by its "fit" node."""
    cls = getattr(import_module(_functions()[f"{name}.fit"]["module_name"]), name)
    estimator = cls(**_arguments(cls, name))
    estimator.fit(**_copy(_arguments(estimator.fit, f"{name}.fit")))
    return estimator


def _receiver(node: str) -> Any:
    """Return the instance a method is called on, if values depend on it."""
    if (key := _receiver_key(node)) is not None:
        return _pool().get(key)
    return _fitted(node.partition(".")[0]) if _needs_fit(node) else None


def _node_values(node: str) -> dict[str, Any]:
    """Return the values of ``audit_data`` for parameters and inputs of a node."""
    return node_values(node, _pool(), _receiver(node))


@cache
def _planned_values(node: str) -> dict[str, Any]:
    """Return the values of a node with stand-ins for figures.

    Most figures need windows, which only the run of the nodes has.
    """
    pool = _pool()
    factories = pool.factories
    pool.factories = factories | dict.fromkeys(FRESH, MagicMock)
    try:
        return _node_values(node)
    finally:
        pool.factories = factories


def inputs(node: str) -> dict[str, Callable[[], Any]]:
    """Return functions creating the data of inputs by their name."""
    meta = _functions()[node]
    values = _planned_values(node)
    receiver_port = (meta.get("class_name") or "").lower() if "." in node else None
    sources = {}
    for port, port_meta in meta.get("inputs", {}).items():
        if port == receiver_port:
            if _needs_fit(node):
                name = node.partition(".")[0]
                sources[port] = lambda name=name: _copy(_fitted(name))
                continue
            key = _receiver_key(node)
        elif port in INPUTS.get(node, {}):
            key = INPUTS[node][port]
        elif port in values:
            sources[port] = lambda port=port: _copy(_node_values(node)[port])
            continue
        elif port_meta.get("optional") and port not in ("subject", "y"):
            continue
        else:
            types = [t for t in port_meta.get("types", []) if t != "array"]
            names = [port, *port_meta.get("accepted_ports", []), *types]
            key = next((name for name in names if name in _pool()), None)
        if key in FRESH:
            # Each node needs its own figure, as nodes close them.
            sources[port] = lambda key=key: _pool().get(key)
        elif key is not None:
            sources[port] = _from_pool(key)
    return sources


def _required(node: str) -> list[str]:
    """Return the parameters without a default, which users have to set."""
    from mne_nodes.backend.io_registry import resolve_function_object

    import mne_nodes_mne

    try:
        function = resolve_function_object(_functions()[node], node, mne_nodes_mne)
        signature = inspect.signature(function)
    except (AttributeError, TypeError, ValueError):
        return []
    return [
        parameter.name
        for parameter in signature.parameters.values()
        if parameter.default is parameter.empty
        and parameter.kind in (parameter.POSITIONAL_OR_KEYWORD, parameter.KEYWORD_ONLY)
    ]


def _can_be_saved(value: Any) -> bool:
    if isinstance(value, np.ndarray):
        return value.dtype.kind in "biuf"
    if isinstance(value, list | tuple):
        return all(map(_can_be_saved, value))
    if isinstance(value, dict):
        return all(_can_be_saved(item) for item in (*value, *value.values()))
    return value is None or type(value) in (str, int, float, bool)


@cache
def _scale_files() -> None:
    """Scale the MRI of the subject whose other files are scaled by nodes."""
    import mne

    subjects_dir = _pool().subjects_dir
    mne.scale_mri(SUBJECT, SCALED_FILES, 1.1, overwrite=True, subjects_dir=subjects_dir)
    for kind in ("bem", "src"):
        for path in (subjects_dir / SCALED_FILES / "bem").glob(f"*-{kind}.fif"):
            path.unlink()


def parameters(node: str) -> dict[str, Any]:
    """Return values for parameters, as they are saved in a pipeline."""
    meta = _functions()[node]
    # Values of inputs are connected instead.
    inputs = meta.get("inputs", {})
    names = [name for name in meta.get("parameters", {}) if name not in inputs]
    values = dict(_planned_values(node))
    for name in _required(node):
        if name not in values and name in _pool() and name not in FRESH:
            values[name] = _pool().get(name)
    # Further options of methods, e.g. "n_cycles"
    if "method_kw" in names:
        options = {k: v for k, v in values.items() if k not in (*names, *inputs)}
        values["method_kw"] = options or None
    result = {}
    for name in names:
        value = values.get(name)
        value = value.item() if isinstance(value, np.generic) else value
        if isinstance(value, MagicMock):
            continue
        if callable(value):
            result[name] = FUNCTION_CODE
        elif value is not None and _can_be_saved(value):
            result[name] = value
    if node in PARAMETERS:
        if PARAMETERS[node].get("subject_to") == SCALED_FILES:
            _scale_files()
        result.update(PARAMETERS[node])
    return result
