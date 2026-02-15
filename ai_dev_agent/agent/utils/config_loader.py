import yaml
import os
from typing import Any


class ConfigLoader:
    """
    Carica configurazioni da un file YAML usando un path assoluto
    basato sulla posizione del progetto, non sulla working directory.
    """

    def __init__(self, path: str = None):
        if path is None:
            base_dir = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
            path = os.path.join(base_dir, "config.yaml")

        self.path = path
        self._config = None

    def load(self) -> dict[str, Any]:
        if self._config is None:
            with open(self.path, "r", encoding="utf-8") as f:
                self._config = yaml.safe_load(f) or {}
        return self._config

    def get(self, key: str, default: Any = None) -> Any:
        config = self.load()
        return config.get(key, default)
