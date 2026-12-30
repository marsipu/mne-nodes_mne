"""Count how often the tutorials and examples of MNE-Python use each node.

The number of scripts is stored as ``usage`` of the node in the configuration.
mne-nodes offers nodes used often first and rarely used ones only on request.
Methods are assigned to their classes by the names and origins of the variables,
as the scripts are only read, not run. Pass a checkout of MNE-Python of the version
in ``mne_version.txt``::

    python tests/count_usage.py path/to/mne-python
"""

from __future__ import annotations

import argparse
import ast
import json
import re
from collections import defaultdict
from collections.abc import Iterable
from importlib.util import find_spec
from pathlib import Path

PACKAGE_DIR = Path(__file__).resolve().parents[1] / "src" / "mne_nodes_mne_functions"
CONFIG_PATH = PACKAGE_DIR / "mne_functions_config.json"

# Used often in scripts, but not useful in a pipeline: nodes load and copy data
# themselves, and show their figures.
NOT_USEFUL = {"load_data", "copy", "show"}
# Classes by usual names of variables, the first match counts
VARIABLES = (
    (r"^raw|_raw$|^empty_room", "Raw"),
    (r"epochs?$|^epo", "Epochs"),
    (r"evoked|^evk|^ev$", "Evoked"),
    (r"ica$", "ICA"),
    (r"info", "Info"),
    (r"annot", "Annotations"),
    (r"montage|^mon$|^dig$", "DigMontage"),
    (r"report", "Report"),
    (r"brain", "Brain"),
    (r"coreg", "Coregistration"),
    (r"label|^aud_|^vis_", "Label"),
    (r"stc_vec|vector", "VectorSourceEstimate"),
    (r"stc.*vol|vol.*stc", "VolSourceEstimate"),
    (r"stc", "SourceEstimate"),
    (r"csd", "CrossSpectralDensity"),
    (r"cov$|^cov", "Covariance"),
    (r"tfr|power|itc", "AverageTFR"),
    (r"spectrum|psd", "Spectrum"),
    (r"dip", "Dipole"),
    (r"csp", "CSP"),
)
# Classes of the results of functions and methods
RESULTS = {
    "EpochsArray": "Epochs",
    "EvokedArray": "Evoked",
    "RawArray": "Raw",
    "apply_inverse": "SourceEstimate",
    "apply_lcmv": "SourceEstimate",
    "average": "Evoked",
    "combine_evoked": "Evoked",
    "compute_psd": "Spectrum",
    "compute_tfr": "AverageTFR",
    "get_montage": "DigMontage",
    "make_fixed_length_epochs": "Epochs",
    "make_standard_montage": "DigMontage",
    "read_epochs": "Epochs",
    "read_evokeds": "Evoked",
    "read_source_estimate": "SourceEstimate",
}
RESULT_PREFIXES = {"read_raw": "Raw", "simulate_raw": "Raw", "tfr_": "AverageTFR"}
# Methods returning an object of the same class
CHAINED = {
    "apply_baseline",
    "apply_function",
    "apply_proj",
    "copy",
    "crop",
    "drop_channels",
    "filter",
    "load_data",
    "notch_filter",
    "pick",
    "pick_types",
    "resample",
    "set_eeg_reference",
    "set_montage",
}
# Methods which objects of other packages have as well
AMBIGUOUS = {
    "append",
    "copy",
    "fit",
    "fit_transform",
    "index",
    "plot",
    "predict",
    "rename",
    "save",
    "score",
    "transform",
    "update",
}


class Script:
    """The uses of nodes in a script.

    Parameters
    ----------
    tree : ast.AST
        The parsed script.
    methods : dict
        The classes with a node for each method.
    """

    def __init__(self, tree: ast.AST, methods: dict[str, set[str]]):
        self.methods = methods
        self.classes = set().union(*methods.values())
        # Imported names of mne: modules, and functions by their original names
        self.modules: set[str] = set()
        self.functions: dict[str, str] = {}
        self.variables: dict[str, str] = {}
        nodes = list(ast.walk(tree))
        for node in nodes:
            self._read_import(node)
        for node in nodes:
            if isinstance(node, ast.Assign) and isinstance(node.targets[0], ast.Name):
                class_name = self._class_of(node.value)
                if class_name is not None:
                    self.variables.setdefault(node.targets[0].id, class_name)
        calls = (self._called(n.func) for n in nodes if isinstance(n, ast.Call))
        self.used = {name for name in calls if name is not None}

    def _read_import(self, node: ast.AST) -> None:
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.split(".")[0] == "mne":
                    self.modules.add((alias.asname or alias.name).split(".")[0])
        elif isinstance(node, ast.ImportFrom):
            module = node.module or ""
            if module.split(".")[0] != "mne":
                return
            for alias in node.names:
                name = alias.asname or alias.name
                if module == "mne" and find_spec(f"mne.{alias.name}") is not None:
                    self.modules.add(name)
                else:
                    self.functions[name] = alias.name

    def _class_of(self, node: ast.AST) -> str | None:
        """Return the class of the value of an expression, if it can be told."""
        if isinstance(node, ast.Subscript):
            return self._class_of(node.value)
        if isinstance(node, ast.Call):
            name = _last_name(node.func)
            if name in CHAINED and isinstance(node.func, ast.Attribute):
                return self._class_of(node.func.value)
            if name in self.classes:
                return name
            prefixes = (c for p, c in RESULT_PREFIXES.items() if name.startswith(p))
            return RESULTS.get(name) or next(prefixes, None)
        name = _last_name(node)
        if name in self.variables:
            return self.variables[name]
        matches = (c for regex, c in VARIABLES if re.search(regex, name.lower()))
        return next(matches, None) if name else None

    def _called(self, func: ast.AST) -> str | None:
        """Return the name of the node for a called function or method."""
        if isinstance(func, ast.Name):
            return self.functions.get(func.id)
        if not isinstance(func, ast.Attribute):
            return None
        root = func.value
        while isinstance(root, ast.Attribute):
            root = root.value
        if isinstance(root, ast.Name) and root.id in self.modules:
            return func.attr
        classes = self.methods.get(func.attr, set())
        class_name = self._class_of(func.value)
        if class_name is None and len(classes) == 1 and func.attr not in AMBIGUOUS:
            class_name = next(iter(classes))
        return f"{class_name}.{func.attr}" if class_name in classes else None


def _last_name(node: ast.AST) -> str:
    """Return e.g. "info" for ``raw.info``."""
    if isinstance(node, ast.Attribute):
        return node.attr
    return node.id if isinstance(node, ast.Name) else ""


def count_usage(config: dict[str, dict], scripts: Iterable[Path]) -> dict[str, int]:
    """Return the number of scripts using each node of the configuration."""
    methods = defaultdict(set)
    for name, meta in config.items():
        if meta.get("class_name"):
            methods[name.rpartition(".")[2]].add(meta["class_name"])
    usage = dict.fromkeys(config, 0)
    for path in scripts:
        tree = ast.parse(path.read_text(encoding="utf-8"))
        for name in Script(tree, methods).used & usage.keys():
            if name.rpartition(".")[2] not in NOT_USEFUL:
                usage[name] += 1
    return usage


def main() -> int:
    """Store the usage of all nodes in the configuration."""
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("mne_python", type=Path, help="Checkout of MNE-Python.")
    folder = parser.parse_args().mne_python
    scripts = [
        p for part in ("tutorials", "examples") for p in folder.glob(f"{part}/**/*.py")
    ]
    if not scripts:
        parser.error(f"No tutorials or examples in {folder}")
    config = json.loads(CONFIG_PATH.read_text(encoding="utf-8"))
    for name, usage in count_usage(config, scripts).items():
        config[name]["usage"] = usage
    CONFIG_PATH.write_text(json.dumps(config, indent=1) + "\n", encoding="utf-8")
    used = sorted(config, key=lambda name: -config[name]["usage"])
    print(f"Read {len(scripts)} scripts, most used: {', '.join(used[:10])}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
