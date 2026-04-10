import pandas as pd

from bike_analytics.domain.entities.bike_record import BikeRecord
from bike_analytics.domain.repositories.bike_data_repository import BikeDataRepository


class CsvBikeDataRepository(BikeDataRepository):
    def __init__(self, csv_path: str) -> None:
        self._csv_path = csv_path

    def list_records(self) -> list[BikeRecord]:
        df = pd.read_csv(self._csv_path)
        return [
            BikeRecord(
                bairro=row["bairro"],
                precisa_manutencao=bool(row["precisa_manutencao"]),
                usa_bike_trabalho=bool(row["usa_bike_trabalho"]),
            )
            for _, row in df.iterrows()
        ]
