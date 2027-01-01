"""MNE function plugin registration and packaged resources."""

from pathlib import Path

PLUGIN_NAME = "mne"
PLUGIN_GITHUB = "https://github.com/marsipu/mne-nodes_mne"
CONFIG_PATH = Path(__file__).parent / "mne_functions_config.json"
SCRIPT_PATH = Path(__file__).parent / "mne_functions.py"
