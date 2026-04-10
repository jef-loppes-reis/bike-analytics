from collections import defaultdict

from bike_analytics.application.dto.prioridade_bairro_dto import PrioridadeBairroDTO
from bike_analytics.domain.repositories.bike_data_repository import BikeDataRepository
from bike_analytics.domain.services.prioridade_service import calcular_necessidade


class GerarPrioridadePorBairroUseCase:
    def __init__(self, repository: BikeDataRepository) -> None:
        self._repository = repository

    def execute(self) -> list[PrioridadeBairroDTO]:
        totais: dict[str, int] = defaultdict(int)

        for record in self._repository.list_records():
            totais[record.bairro] += calcular_necessidade(record)

        return [
            PrioridadeBairroDTO(bairro=bairro, necessidade=valor)
            for bairro, valor in sorted(totais.items())
        ]
