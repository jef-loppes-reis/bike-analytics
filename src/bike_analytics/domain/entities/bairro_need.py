from dataclasses import dataclass


@dataclass(frozen=True)
class BairroNeed:
    bairro: str
    necessidade: int
