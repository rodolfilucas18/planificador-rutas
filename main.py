# main.py
import datos
import calculos
import validacion


def mostrar_ruta(ruta):
    if not ruta:
        print("La ruta está vacía.")
        return
    for i, d in enumerate(ruta, start=1):
        print(f"{i}. {d['nombre']} ({d['lat']}, {d['lon']})")
        print(f"   {calculos.generar_link_maps(d['lat'], d['lon'])}")
    print(f"Distancia total aproximada: {calculos.distancia_total_km(ruta)} km")


def agregar_destino(ruta):
    nombre = input("Nombre: ").strip()
    if not validacion.validar_nombre(nombre):
        print("✗ El nombre no puede estar vacío.")
        return False
    lat = validacion.convertir_coordenada(input("Latitud: "))
    lon = validacion.convertir_coordenada(input("Longitud: "))
    if lat is None or lon is None or not validacion.es_coordenada_valida(lat, lon):
        print("✗ Coordenadas inválidas (lat: -90 a 90, lon: -180 a 180).")
        return False
    ruta.append({"nombre": nombre, "lat": lat, "lon": lon})
    print("✓ Destino agregado")
    return True


def eliminar_destino(ruta):
    if not ruta:
        print("No hay destinos para eliminar.")
        return False
    mostrar_ruta(ruta)
    try:
        numero = int(input("Número de destino a eliminar: "))
        if 1 <= numero <= len(ruta):
            quitado = ruta.pop(numero - 1)
            print(f"✓ '{quitado['nombre']}' eliminado")
            return True
    except ValueError:
        pass
    print("✗ Número inválido.")
    return False


def autoguardar(ruta, archivo):
    if datos.guardar_ruta(ruta, archivo):
        print("✓ Ruta guardada automáticamente")


def elegir_ruta_existente():
    archivos = datos.listar_rutas()
    if not archivos:
        print("No hay rutas guardadas.")
        return None
    print("Rutas disponibles:")
    for i, nombre in enumerate(archivos, start=1):
        print(f"{i}. {nombre}")
    try:
        numero = int(input("Elegir ruta (número): "))
        if 1 <= numero <= len(archivos):
            return archivos[numero - 1]
    except ValueError:
        pass
    print("✗ Opción inválida.")
    return None


def mostrar_menu(archivo, ruta):
    print("\n╔════════════════════════════════════════╗")
    print("║     GESTOR DE RUTAS GEOGRÁFICAS        ║")
    print("╚════════════════════════════════════════╝")
    if archivo:
        print(f"\nRuta actual: {archivo} ({len(ruta)} destinos)\n")
    else:
        print("\nRuta actual: ninguna\n")
    print("1. Ver ruta actual")
    print("2. Agregar destino")
    print("3. Eliminar destino")
    print("4. Nueva ruta")
    print("5. Cargar ruta existente")
    print("6. Ver análisis (Pandas)")
    print("7. Exportar reporte")
    print("8. Salir")


def main():
    datos.crear_ruta_ejemplo_si_no_hay()
    archivo_actual = "ejemplo.csv"
    ruta_actual = datos.cargar_ruta(archivo_actual)
    primera_vez = True

    while True:
        if not primera_vez:
            input("\nPresioná Enter para volver al menú...")
        primera_vez = False
        mostrar_menu(archivo_actual, ruta_actual)
        opcion = input("\nOpción: ").strip()

        if opcion in ("1", "2", "3", "6", "7") and not archivo_actual:
            print("✗ Primero creá una ruta nueva (4) o cargá una existente (5).")
            continue

        if opcion == "1":
            mostrar_ruta(ruta_actual)

        elif opcion == "2":
            if agregar_destino(ruta_actual):
                autoguardar(ruta_actual, archivo_actual)

        elif opcion == "3":
            if eliminar_destino(ruta_actual):
                autoguardar(ruta_actual, archivo_actual)

        elif opcion == "4":
            nombre = input("Nombre de la nueva ruta: ").strip().replace(" ", "_")
            if not validacion.validar_nombre(nombre):
                print("✗ El nombre no puede estar vacío.")
                continue
            if not nombre.endswith(".csv"):
                nombre += ".csv"
            archivo_actual = nombre
            ruta_actual = []
            autoguardar(ruta_actual, archivo_actual)

        elif opcion == "5":
            elegido = elegir_ruta_existente()
            if elegido:
                archivo_actual = elegido
                ruta_actual = datos.cargar_ruta(archivo_actual)
                print(f"✓ Ruta '{archivo_actual}' cargada ({len(ruta_actual)} destinos)")

        elif opcion == "6":
            datos.analizar_ruta(archivo_actual)

        elif opcion == "7":
            formato = input("Formato (1=TXT, 2=CSV): ").strip()
            nombre = input("Nombre del archivo: ").strip()
            if not validacion.validar_nombre(nombre):
                print("✗ El nombre no puede estar vacío.")
            elif formato == "1":
                datos.exportar_reporte_txt(ruta_actual, nombre)
            elif formato == "2":
                datos.exportar_reporte_csv(ruta_actual, nombre)
            else:
                print("✗ Formato inválido.")

        elif opcion == "8":
            if archivo_actual:
                datos.guardar_ruta(ruta_actual, archivo_actual)
            print("¡Hasta luego! Ruta guardada automáticamente.")
            break

        else:
            print("✗ Opción inválida.")


if __name__ == "__main__":
    main()