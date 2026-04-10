from abc import ABC, abstractmethod

from bike_analytics.domain.entities.bike_record import BikeRecord


class BikeDataRepository(ABC):
    @abstractmethod
    def list_records(self) -> list[BikeRecord]:
        """Retorna todos os registros de bicicletas."""
        raise NotImplementedError
