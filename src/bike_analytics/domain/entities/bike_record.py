from dataclasses import dataclass


@dataclass(frozen=True)
class BikeRecord:
    bairro: str
    precisa_manutencao: bool
    usa_bike_trabalho: bool
