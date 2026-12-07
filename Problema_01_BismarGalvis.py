
# UNAD - Fundamentos de Programación
# Fase 5 - Evaluación Final POA
# Problema 1: Compromiso de clientes

# Matriz de sesiones de clientes
# [ID, duracion en segundos, numero de clics]

SESIONES_CLIENTES = [
    ["CL001", 240, 12],
    ["CL002", 45, 10],
    ["CL003", 300, 2],
    ["CL004", 120, 5],
    ["CL005", 180, 8],
    ["CL006", 60, 3],
    ["CL007", 181, 9]
]


def clasificar_compromiso(duracion, clics):
    """Clasifica el compromiso de una sesión."""

    if duracion > 180 and clics > 8:
        return "Alto"

    elif duracion < 60 or clics < 3:
        return "Bajo"

    else:
        return "Medio"


def generar_informe(sesiones):
    """Presenta la clasificación de cada cliente."""

    print("===== INFORME DE COMPROMISO =====")

    for sesion in sesiones:
        id_cliente = sesion[0]
        duracion = sesion[1]
        clics = sesion[2]

        clasificacion = clasificar_compromiso(
            duracion, clics
        )

        print(
            f"Cliente: {id_cliente} | "
            f"Compromiso: {clasificacion}"
        )


# Ejecución principal
generar_informe(SESIONES_CLIENTES)
