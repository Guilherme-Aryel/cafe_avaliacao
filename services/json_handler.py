import json
from pathlib import Path
from typing import Any


class JSONHandler:
    def __init__(self, file_path: Path) -> None:
        self.file_path = file_path

    def read_json(self, default: Any = None, filepath: Path | None = None) -> Any:
        filepath = self.file_path if filepath is None else filepath

        with open(filepath, "r") as file:
            try:
                return json.load(file) if file.readable() else default
            except json.JSONDecodeError:
                return default

    def write_json(self, data: Any, ensure_ascii: bool = False) -> None:
        with open(self.file_path, "w") as file:
            json.dump(data, file, indent=4, ensure_ascii=ensure_ascii)
