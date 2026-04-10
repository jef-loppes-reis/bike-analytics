from bike_analytics.application.use_cases.gerar_mapa_prioridade import GerarMapaPrioridadeUseCase
from bike_analytics.application.use_cases.gerar_prioridade_por_bairro import (
    GerarPrioridadePorBairroUseCase,
)
from bike_analytics.infrastructure.data.csv_bike_data_repository import CsvBikeDataRepository
from bike_analytics.infrastructure.data.geojson_repository import GeoJsonRepository
from bike_analytics.infrastructure.map.folium_map_renderer import FoliumMapRenderer


def run() -> None:
    bike_repository = CsvBikeDataRepository("src/bike_analytics/data/dados.txt")
    geojson_repository = GeoJsonRepository("src/bike_analytics/data/bairros.geojson")
    renderer = FoliumMapRenderer()

    prioridades = GerarPrioridadePorBairroUseCase(bike_repository).execute()
    geojson = geojson_repository.load()

    GerarMapaPrioridadeUseCase(renderer).execute(
        prioridades=prioridades,
        geojson=geojson,
        output_html="mapa_profissional.html",
    )


if __name__ == "__main__":
    run()
