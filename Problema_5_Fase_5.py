"""Problema 5 - Matriz de tareas y recursos.

Estructura de la matriz (una fila por tarea):
    Columna 0: ID de Tarea
    Columna 1: Estado ("Completado", "Pendiente", "En Curso")
    Columna 2: Recurso Asignado
"""

DATOS_PROYECTO = [
    [101, "Completado", "Ana"],
    [102, "Pendiente", "Luis"],
    [103, "En Curso", "Ana"],
    [104, "Pendiente", "Marta"],
]

INDICE_ID = 0
INDICE_ESTADO = 1
INDICE_RECURSO = 2
ESTADOS_VALIDOS = ("Completado", "Pendiente", "En Curso")


def contar_tareas_por_estado(matriz, estado_objetivo):
    """Cuenta cuántas tareas tienen un estado específico.

    Retorna un entero. Lanza ValueError si el estado no es válido.
    """
    if estado_objetivo not in ESTADOS_VALIDOS:
        raise ValueError(f"Estado no válido: {estado_objetivo!r}")
    contador = 0
    for tarea in matriz:
        if tarea[INDICE_ESTADO] == estado_objetivo:
            contador += 1
    return contador


def obtener_asignacion_recurso(matriz):
    """Transpone la matriz y retorna la columna de recursos asignados.

    Lanza ValueError si la matriz está vacía.
    """
    if not matriz:
        raise ValueError("La matriz está vacía")
    filas = len(matriz)
    columnas = len(matriz[0])

    transpuesta = []
    for j in range(columnas):
        columna_actual = [matriz[i][j] for i in range(filas)]
        transpuesta.append(columna_actual)

    return transpuesta[INDICE_RECURSO]


def main():
    """Ejecuta el análisis y muestra los resultados."""
    estado_buscado = "Pendiente"
    try:
        conteo_pendientes = contar_tareas_por_estado(DATOS_PROYECTO, estado_buscado)
        asignaciones = obtener_asignacion_recurso(DATOS_PROYECTO)
        print(f"Número de tareas '{estado_buscado}': {conteo_pendientes}")
        print(f"Asignación de recursos (por columna): {asignaciones}")
    except (ValueError, IndexError) as e:
        print(f"Error en el análisis: {e}")


if __name__ == "__main__":
    main()
