from bike_analytics.domain.entities.bike_record import BikeRecord


def calcular_necessidade(record: BikeRecord) -> int:
    """Calcula prioridade: manutencao pesa 2, trabalho pesa 1."""
    return int(record.precisa_manutencao) * 2 + int(record.usa_bike_trabalho)
