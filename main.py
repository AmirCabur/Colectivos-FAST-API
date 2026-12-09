from fastapi import FastAPI, Query
from geopy.distance import geodesic
import uvicorn

app = FastAPI(title="API Localizacion Colectivos CABA - Linea 115")

UMBRAL_ALERTA_METROS = 15.0

PARADAS_115 = [
    {"calle": "CNEL. ROCA AV.", "altura": 6120, "av_corta": "LISANDRO DE LA TORRE AV.", "lat": -34.692292, "lon": -58.463379},
    {"calle": "CNEL. ROCA AV.", "altura": 6083, "av_corta": "LISANDRO DE LA TORRE AV.", "lat": -34.691440, "lon": -58.463020},
    {"calle": "CNEL. ROCA AV.", "altura": 5788, "av_corta": "SOLDADO DE LA FRONTERA AV.", "lat": -34.689114, "lon": -58.460137},
    {"calle": "LARRAZÁBAL AV.", "altura": 4573, "av_corta": "GRAL. FRANCISCO FERNANDEZ DE LA CRUZ AV.", "lat": -34.680736, "lon": -58.465372},
    {"calle": "LARRAZÁBAL AV.", "altura": 5247, "av_corta": "CNEL. ROCA AV.", "lat": -34.686156, "lon": -58.458079},
    {"calle": "CNEL. ROCA AV.", "altura": 5332, "av_corta": "LARRAZÁBAL AV.", "lat": -34.685060, "lon": -58.455750},
    {"calle": "CNEL. ROCA AV.", "altura": 4708, "av_corta": "ESCALADA AV.", "lat": -34.681120, "lon": -58.451215},
    {"calle": "CNEL. ROCA AV.", "altura": 3998, "av_corta": "LACARRA AV.", "lat": -34.672790, "lon": -58.445862},
    {"calle": "VARELA AV.", "altura": 2226, "av_corta": "PERITO MORENO AV.", "lat": -34.651813, "lon": -58.442974},
    {"calle": "VARELA AV.", "altura": 2526, "av_corta": "GRAL. FRANCISCO FERNANDEZ DE LA CRUZ AV.", "lat": -34.653890, "lon": -58.440347},
    {"calle": "RIESTRA AV.", "altura": 2490, "av_corta": "VARELA AV.", "lat": -34.649837, "lon": -58.442825},
    {"calle": "INTEDENTE FRANCISCO RABANAL AV.", "altura": 2316, "av_corta": "VARELA AV.", "lat": -34.660101, "lon": -58.429415},
    {"calle": "INTEDENTE FRANCISCO RABANAL AV.", "altura": 1606, "av_corta": "DEL BARCO CENTENERA AV.", "lat": -34.656753, "lon": -58.421559},
    {"calle": "RIESTRA AV.", "altura": 1580, "av_corta": "DEL BARCO CENTENERA AV.", "lat": -34.645211, "lon": -58.431523},
    {"calle": "INTEDENTE FRANCISCO RABANAL AV.", "altura": 1330, "av_corta": "SAENZ AV.", "lat": -34.655020, "lon": -58.417035},
    {"calle": "SAENZ AV.", "altura": 850, "av_corta": "PERITO MORENO AV.", "lat": -34.649973, "lon": -58.416189},
    {"calle": "ALMAFUERTE AV.", "altura": 806, "av_corta": "SAENZ AV.", "lat": -34.647440, "lon": -58.415530},
    {"calle": "DIOGENES TABORDA", "altura": 6, "av_corta": "CASEROS AV.", "lat": -34.638605, "lon": -58.413086},
    {"calle": "MAZA", "altura": 2120, "av_corta": "CHICLANA AV.", "lat": -34.636262, "lon": -58.413701},
    {"calle": "MAZA", "altura": 1724, "av_corta": "JUAN DE GARAY AV.", "lat": -34.631516, "lon": -58.414434},
    {"calle": "MAZA", "altura": 1512, "av_corta": "PAVON AV.", "lat": -34.629077, "lon": -58.414488},
    {"calle": "MAZA", "altura": 1210, "av_corta": "SAN JUAN AV.", "lat": -34.625535, "lon": -58.414616},
    {"calle": "MAZA", "altura": 812, "av_corta": "INDEPENDENCIA AV.", "lat": -34.621043, "lon": -58.415018},
    {"calle": "MAZA", "altura": 402, "av_corta": "BELGRANO AV.", "lat": -34.615850, "lon": -58.415687},
    {"calle": "BELGRANO AV.", "altura": 3036, "av_corta": "JUJUY AV.", "lat": -34.615236, "lon": -58.408940},
    {"calle": "CATAMARCA", "altura": 342, "av_corta": "BELGRANO AV.", "lat": -34.614175, "lon": -58.406332},
    {"calle": "CATAMARCA", "altura": 102, "av_corta": "HIPOLITO YRIGOYEN AV.", "lat": -34.611470, "lon": -58.407256},
    {"calle": "CORRIENTES AV.", "altura": 2574, "av_corta": "PUEYRREDON AV.", "lat": -34.604820, "lon": -58.403282},
    {"calle": "CORRIENTES AV.", "altura": 1812, "av_corta": "CALLAO AV.", "lat": -34.604507, "lon": -58.392592},
    {"calle": "CORRIENTES AV.", "altura": 834, "av_corta": "PRES. ROQUE SAENZ PEÑA AV.", "lat": -34.603607, "lon": -58.378596},
    {"calle": "LEANDRO N. ALEM AV.", "altura": 771, "av_corta": "CORDOBA AV.", "lat": -34.598723, "lon": -58.370932},
    {"calle": "GILARDO GILARDI", "altura": 1287, "av_corta": "DR. JOSE MARIA RAMOS MEJIA AV.", "lat": -34.591129, "lon": -58.373212},
    {"calle": "INMIGRANTES AV.", "altura": 1920, "av_corta": "ANTARTIDA ARGENTINA AV.", "lat": -34.587079, "lon": -58.371000},
]


@app.get("/api/localizacion")
def obtener_parada_cercana(
    lat: float = Query(..., description="Latitud actual del usuario"),
    lon: float = Query(..., description="Longitud actual del usuario"),
):
    origen = (lat, lon)
    parada_cercana = None
    menor_distancia = float("inf")

    for parada in PARADAS_115:
        destino = (parada["lat"], parada["lon"])
        distancia = geodesic(origen, destino).meters

        if distancia < menor_distancia:
            menor_distancia = distancia
            parada_cercana = parada

    return {
        "calle": parada_cercana["calle"],
        "altura": parada_cercana["altura"],
        "Av. Corta": parada_cercana["av_corta"],
        "distancia_metros": round(menor_distancia, 2),
        "alerta": menor_distancia < UMBRAL_ALERTA_METROS,
    }


if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
