# validacion.py

def es_coordenada_valida(lat, lon):
    try:
        lat = float(lat)
        lon = float(lon)
        return -90 <= lat <= 90 and -180 <= lon <= 180
    except (ValueError, TypeError):
        return False


def validar_nombre(nombre):
    return isinstance(nombre, str) and nombre.strip() != ""


def convertir_coordenada(texto):
    try:
        return float(str(texto).strip().replace(",", "."))
    except ValueError:
        return None