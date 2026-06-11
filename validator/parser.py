import yaml
import json
import pathlib 
from validator.exceptions import FileNotFoundError, ValidationError

class ConfigParser:
    def __init__(self, filepath):
        self.filepath = pathlib.Path(filepath)
        self.data = None

    def load(self):
        """Load config file (YAML/JSON/ENV)"""
        if not self.filepath.exists():
            raise FileNotFoundError(f"File not found: {self.filepath}")
        if self.filepath.suffix == '.yaml' or self.filepath.suffix == '.yml':
            with open(self.filepath) as f:
                self.data = yaml.safe_load(f)
        elif self.filepath.suffix == '.json':
            with open(self.filepath) as f:
                self.data = json.load(f)
        elif self.filepath.suffix == '.env':
            self.data = self._parse_env()
        else:
            raise ValidationError(f"Unsupported file type: {self.filepath.suffix}")

        return self.data

def _parse_env(self):
    """Parse .env file into dict"""
    env_dict = {}
    with open(self.filepath) as f:
        for line in f:
            line = line.strip()
            if line and not line.startwith('#'):
                key, value = line.split('=', 1)
                env_dict[key] = value
    return env_dict
