from dataclasses import dataclass


@dataclass(frozen=True)
class PrioridadeBairroDTO:
    bairro: str
    necessidade: int
