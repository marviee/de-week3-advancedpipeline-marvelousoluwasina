import configparser
from pathlib import Path

class ConfigManager:
    """Loads configuration settings for the pipeline from a .cfg file."""

    def __init__(self, config_path="pipeline.cfg"):
        self.config_path = Path(config_path)
        self.config = configparser.ConfigParser()

        if not self.config_path.exists():
            raise FileNotFoundError(f"Config file not found: {self.config_path}")

        self.config.read(self.config_path)

    def get(self, section, key, fallback=None):
        return self.config.get(section, key, fallback=fallback)

    def getint(self, section, key, fallback=None):
        return self.config.getint(section, key, fallback=fallback)

    def getfloat(self, section, key, fallback=None):
        return self.config.getfloat(section, key, fallback=fallback)

