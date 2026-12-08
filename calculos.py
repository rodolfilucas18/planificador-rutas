# calculos.py

def distancia_entre(lat1, lon1, lat2, lon2):
    """Distancia euclidiana simplificada (en grados)."""
    return ((lat2 - lat1) ** 2 + (lon2 - lon1) ** 2) ** 0.5


def distancia_km(lat1, lon1, lat2, lon2):
    """Convierte la distancia en grados a km aproximados."""
    return round(distancia_entre(lat1, lon1, lat2, lon2) * 111, 1)


def punto_medio(lat1, lon1, lat2, lon2):
    """Retorna el punto medio entre dos coordenadas."""
    return ((lat1 + lat2) / 2, (lon1 + lon2) / 2)


def generar_link_maps(lat, lon):
    """Genera un link de Google Maps para una coordenada."""
    return f"https://www.google.com/maps?q={lat},{lon}"


def distancia_total_km(ruta):
    """Suma la distancia entre destinos consecutivos."""
    total = 0
    for i in range(len(ruta) - 1):
        a, b = ruta[i], ruta[i + 1]
        total += distancia_km(a["lat"], a["lon"], b["lat"], b["lon"])
    return round(total, 1)