import json
from pathlib import Path


class GeoJsonRepository:
    def __init__(self, geojson_path: str) -> None:
        self._geojson_path = Path(geojson_path)

    def load(self) -> dict:
        with self._geojson_path.open("r", encoding="utf-8") as file:
            return json.load(file)
