import folium

from bike_analytics.application.dto.prioridade_bairro_dto import PrioridadeBairroDTO


class FoliumMapRenderer:
    def render(self, prioridades: list[PrioridadeBairroDTO], geojson: dict, output_html: str) -> None:
        mapa = folium.Map(location=[-15.83, -48.05], zoom_start=11, tiles="CartoDB positron")

        valores_por_bairro = {item.bairro: item.necessidade for item in prioridades}
        for feature in geojson.get("features", []):
            bairro = feature.get("properties", {}).get("bairro", "")
            feature["properties"]["necessidade"] = valores_por_bairro.get(bairro, 0)

        folium.GeoJson(
            geojson,
            style_function=self._estilo,
            tooltip=folium.GeoJsonTooltip(
                fields=["bairro", "necessidade"],
                aliases=["Bairro:", "Prioridade:"],
                localize=True,
            ),
        ).add_to(mapa)

        mapa.save(output_html)

    @staticmethod
    def _estilo(feature: dict) -> dict:
        valor = feature["properties"].get("necessidade", 0)
        if valor >= 8:
            cor = "#800026"
        elif valor >= 5:
            cor = "#FC4E2A"
        else:
            cor = "#FEB24C"

        return {"fillColor": cor, "color": "black", "weight": 1, "fillOpacity": 0.7}
