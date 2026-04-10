import folium
import pandas as pd


df = pd.read_csv('./src/bike_analytics/data/dados.txt')

# mapa = folium.Map(
#     location=[-15.83, -48.05],
#     zoom_start=11
# )


# for _, row in df.iterrows():

#     folium.CircleMarker(
#         location=[row["latitude"], row["longitude"]],
#         radius=5,
#         popup=row["bairro"],
#     ).add_to(mapa)

# mapa.save("mapa.html")

# -------------------------------------

# Criar indicador (ex: necessidade de manutenção)
# df["necessidade"] = df["precisa_manutencao"].astype(int)

df["necessidade"] = (
    df["precisa_manutencao"].astype(int) * 2 +
    df["usa_bike_trabalho"].astype(int)
)

# Agrupar por bairro
dados_agrupados = df.groupby("bairro")["necessidade"].sum().reset_index()

# Criar mapa base
mapa = folium.Map(
    location=[-15.83, -48.05],
    zoom_start=11,
    tiles='CartoDB positron'
)

# # ⚠️ GeoJSON simples (simulado)
# geojson = {
#     "type": "FeatureCollection",
#     "features": []
# }

geojson = {
  "type": "FeatureCollection",
  "features": [
    {"type": "Feature", "properties": {"bairro": "Ceilândia"},
     "geometry": {"type": "Polygon","coordinates": [[[-48.11,-15.82],[-48.09,-15.82],[-48.09,-15.80],[-48.11,-15.80],[-48.11,-15.82]]]}},

    {"type": "Feature", "properties": {"bairro": "Sol Nascente"},
     "geometry": {"type": "Polygon","coordinates": [[[-48.14,-15.80],[-48.12,-15.80],[-48.12,-15.78],[-48.14,-15.78],[-48.14,-15.80]]]}},

    {"type": "Feature", "properties": {"bairro": "Taguatinga"},
     "geometry": {"type": "Polygon","coordinates": [[[-48.07,-15.84],[-48.05,-15.84],[-48.05,-15.82],[-48.07,-15.82],[-48.07,-15.84]]]}},

    {"type": "Feature", "properties": {"bairro": "Samambaia"},
     "geometry": {"type": "Polygon","coordinates": [[[-48.09,-15.88],[-48.07,-15.88],[-48.07,-15.86],[-48.09,-15.86],[-48.09,-15.88]]]}},

    {"type": "Feature", "properties": {"bairro": "Recanto das Emas"},
     "geometry": {"type": "Polygon","coordinates": [[[-48.07,-15.91],[-48.05,-15.91],[-48.05,-15.89],[-48.07,-15.89],[-48.07,-15.91]]]}},

    {"type": "Feature", "properties": {"bairro": "Plano Piloto"},
     "geometry": {"type": "Polygon","coordinates": [[[-47.94,-15.79],[-47.92,-15.79],[-47.92,-15.77],[-47.94,-15.77],[-47.94,-15.79]]]}},

    {"type": "Feature", "properties": {"bairro": "Águas Claras"},
     "geometry": {"type": "Polygon","coordinates": [[[-48.03,-15.84],[-48.01,-15.84],[-48.01,-15.82],[-48.03,-15.82],[-48.03,-15.84]]]}}
  ]
}


for _, row in dados_agrupados.iterrows():
    geojson["features"].append({
        "type": "Feature",
        "properties": {
            "bairro": row["bairro"],
            "necessidade": row["necessidade"]
        },
        "geometry": {
            "type": "Point",
            "coordinates": [-48.05, -15.83]
        }
    })

# Choropleth (visual simples)
folium.Choropleth(
    geo_data=geojson,
    data=dados_agrupados,
    columns=["bairro", "necessidade"],
    key_on="feature.properties.bairro",
    fill_color="Reds",
    fill_opacity=0.7,
    line_opacity=0.3,
    legend_name="Necessidade de Manutenção"
).add_to(mapa)

mapa.save("mapa_choropleth.html")
