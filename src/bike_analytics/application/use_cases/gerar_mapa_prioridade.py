from bike_analytics.application.dto.prioridade_bairro_dto import PrioridadeBairroDTO


class GerarMapaPrioridadeUseCase:
    def __init__(self, renderer: object) -> None:
        self._renderer = renderer

    def execute(
        self,
        prioridades: list[PrioridadeBairroDTO],
        geojson: dict,
        output_html: str,
    ) -> None:
        self._renderer.render(prioridades=prioridades, geojson=geojson, output_html=output_html)
