# mne-nodes_mne

This is a plugin for [mne-nodes](https://github.com/marsipu/mne-nodes), which contains the functions, instantiatable classes and their methods from [mne-python](https://github.com/mne-tools/mne-python).

The nodes are selected by the package API placeholders in
`src/mne_nodes_mne/mne_functions.py`, grouped by category directives
(`# mne-nodes-category: ...`). `module:Class.*` selects all public methods of a
class. The configuration is generated from the latest stable release of
[mne-python](https://github.com/mne-tools/mne-python) by the [audit](#audit),
which keeps only the nodes that work. To add or remove nodes, edit these lines
and run the audit.

Plot functions which the `plot` node of mne-nodes covers completely are left out, see
[AUDIT.md](AUDIT.md). Keep their placeholders, as mne-nodes generates the views of the
`plot` node from them.

> **Caution:** This is mainly used to expand capabilities of [mne-nodes](https://github.com/marsipu/mne-nodes). Nodes that fail the [audit](#audit) are left out until they are fixed, see [AUDIT.md](AUDIT.md). The configuration is generated automatically from [mne-python](https://github.com/mne-tools/mne-python) and may change when the upstream package is updated.

## Install and load

Run `python -m pip install .` (or `python -m pip install -e .` for development).
This also installs the optional dependencies of mne-python, which some nodes need.
In mne-nodes, choose **Plugins > Load Installed Plugin...** and select
`mne`. Installation alone does not activate the plugin.
For local loading without installation, select
`src/mne_nodes_mne/mne_functions_config.json` using
**Plugins > Load Plugin from Path**.

## Audit

`tests/run_function_node_audit.py` generates the configuration from the
placeholders with the installed mne, using the generator of
[mne-nodes](https://github.com/marsipu/mne-nodes). It renders every node in a
node viewer and executes it like a generated pipeline: with its default
parameters and inputs from the `tests/tiny_bids` dataset of mne-nodes and its
test derivatives, an MEG and EEG recording with its source modeling data and
short cHPI, fNIRS and eye-tracking recordings. `tests/audit_data.py` provides
these data and the values of required parameters, which users set in mne-nodes.
Inputs without test data are produced by other nodes, for example a fitted `CSP`
for `CSP.transform` by `CSP.fit`. Worker processes run the nodes, so a crash or
hang only affects one node.

Only the nodes that render and execute without errors are written to
`mne_functions_config.json`, and the nodes that need external software like
FreeSurfer, which were tested manually (`EXTERNAL` in `tests/audit_data.py`).
`AUDIT.md` lists the others with the reason, until they are fixed, and the
selected objects that cannot be nodes. Run it with the
latest stable mne and mne-nodes checked out next to this repository (or set
`MNE_NODES_TINY_BIDS`):

```shell
python tests/run_function_node_audit.py
```

3D figures need a display, on Linux without one e.g. `xvfb-run`; their windows
open briefly. `--functions` audits only the given nodes and writes their report
to `tests/audit_selection.md`, without changing the configuration:

```shell
python tests/run_function_node_audit.py --functions Raw.filter apply_inverse
```

## Standard test

The standard test of mne-nodes runs all nodes together in one pipeline of the
application. `tests/node_data.py` provides the data of the audit for it and lists the
nodes that can't be tested:

```shell
python -m mne_nodes.plugin_check --all-nodes
```

## Usage

mne-nodes suggests the nodes which many tutorials and examples of MNE-Python use, and
offers rarely used ones only on request. `tests/count_usage.py` counts the scripts using
each node and stores the number as `usage` in the configuration. The audit writes the
configuration without it, so run this afterwards with a checkout of mne-python of the
same version:

```shell
python tests/count_usage.py ../mne-python
```

## Updates

The workflow `update_mne_functions.yml` runs the audit and counts the usage every month
when a new stable mne release is out, and opens a pull request if the configuration
changed.

## Package structure and publishing

Runtime Python modules and JSON resources live in `src/mne_nodes_mne/`.
The root contains `pyproject.toml`, `README.md` and the BSD-3-Clause `LICENSE`.
Wheels and source distributions explicitly include the package and its resources.
Versioning uses Git tags via Hatch-VCS, with a fallback for untagged source copies;
source distributions retain the built version when rebuilt without Git.

```shell
python -m pip install build twine
python -m build
python -m twine check dist/*
python -m twine upload dist/*
```

Review the version, dependencies, licensing and package-index name before release.
After moving an existing checkout to this layout, reinstall editable installations
and restart mne-nodes.
