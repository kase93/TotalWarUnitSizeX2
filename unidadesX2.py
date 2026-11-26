import re


def duplicar_unidades_y_profundidad(
    archivo_entrada="export_descr_unit.txt",
    archivo_salida="export_descr_unit_mod.txt",
):
    with open(archivo_entrada, "r", encoding="latin-1") as f:
        lineas = f.readlines()

    lineas_modificadas = []
    bloque_actual = []
    en_unidad = False

    for linea in lineas:
        linea_strip = linea.strip()

        # Detectar el inicio de un bloque de unidad
        if linea_strip.startswith("type"):
            if bloque_actual:
                lineas_modificadas.extend(procesar_bloque(bloque_actual))
                bloque_actual = []
            en_unidad = True

        if en_unidad:
            bloque_actual.append(linea)
        else:
            lineas_modificadas.append(linea)

    # Procesar el último bloque si el archivo termina justo ahí
    if bloque_actual:
        lineas_modificadas.extend(procesar_bloque(bloque_actual))

    with open(archivo_salida, "w", encoding="latin-1") as f:
        f.writelines(lineas_modificadas)

    print(
        f"¡Proceso completado! Archivo modificado guardado como '{archivo_salida}'."
    )


def procesar_bloque(bloque):
    # 1. Comprobar si la unidad debe ser ignorada (Filtro ["ship", "siege"])
    es_ship_o_siege = False

    for linea in bloque:
        linea_limpia = linea.strip()

        # Filtrar por categoría (ship o siege)
        if linea_limpia.startswith("category"):
            partes = linea_limpia.split()
            if len(partes) > 1 and partes[1].lower() in ["ship", "siege"]:
                es_ship_o_siege = True
                break

        # Filtrar si utiliza motores de asedio/artillería
        if linea_limpia.startswith("engine"):
            es_ship_o_siege = True
            break

    # Si es barco o artillería, devolver el bloque intacto
    if es_ship_o_siege:
        return bloque

    # 2. Modificar soldier y formation
    bloque_modificado = []

    for linea in bloque:
        linea_limpia = linea.strip()

        # Modificar 'soldier' (Multiplicar tropas por 2, límite máx engine: 240/253)
        if linea_limpia.startswith("soldier"):
            # Formato EDU: soldier <model_name>, <count>, <extras>, <mass>
            partes = [p.strip() for p in linea_limpia.split(",")]
            if len(partes) >= 2:
                # La segunda parte contiene el número de tropas (p. ej. 'soldier hastati', '60')
                sub_partes = partes[0].rsplit(maxsplit=1)
                num_tropas = int(partes[1])
                partes[1] = str(min(num_tropas * 2, 240))  # Cap en 240
                linea = ", ".join(partes) + "\n"

        # Modificar 'formation' (Multiplicar la profundidad por 2)
        elif linea_limpia.startswith("formation"):
            # Formato EDU: formation <side_spacing>, <long_spacing>, <side_spacing_tight>, <long_spacing_tight>, <rows>, <formations>
            partes = [p.strip() for p in linea_limpia.split(",")]
            if len(partes) >= 5:
                # El 5º parámetro (índice 4) es el número de filas / profundidad por defecto
                filas = int(partes[4])
                partes[4] = str(filas * 2)
                linea = ", ".join(partes) + "\n"

        bloque_modificado.append(linea)

    return bloque_modificado


# Ejecutar el script
if __name__ == "__main__":
    duplicar_unidades_y_profundidad()