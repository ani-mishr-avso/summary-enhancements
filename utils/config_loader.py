import yaml

from pathlib import Path


BASE_DIR = Path(__file__).parent.parent
CONFIG_DIR = BASE_DIR / "config"
PROMPTS_DIR = BASE_DIR / "prompts"


def load_config() -> dict:
    """
    Load a config from the config directory.

    Returns:
        dict: The config.
    """
    config_path = CONFIG_DIR / "config.yaml"
    with open(config_path, "r") as f:
        config = yaml.safe_load(f)
    return config
