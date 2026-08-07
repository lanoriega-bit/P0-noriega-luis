"""Primera implementación de multiplicación de matrices."""


def mimatmul(A, B):
    """Multiplica dos matrices bidimensionales representadas como listas.

    Esta versión inicial admite matrices rectangulares no vacías y comprueba
    que sus dimensiones sean compatibles.
    """
    if not A or not B:
        raise ValueError("Las matrices no pueden estar vacías.")

    if any(not isinstance(fila, list) or not fila for fila in A + B):
        raise ValueError("Cada matriz debe contener filas no vacías.")

    columnas_a = len(A[0])
    columnas_b = len(B[0])

    if any(len(fila) != columnas_a for fila in A):
        raise ValueError("La matriz A debe ser rectangular.")

    if any(len(fila) != columnas_b for fila in B):
        raise ValueError("La matriz B debe ser rectangular.")

    if columnas_a != len(B):
        raise ValueError("Las dimensiones de A y B no son compatibles.")

    resultado = []

    for i in range(len(A)):
        fila_resultado = []

        for j in range(columnas_b):
            valor = 0

            for k in range(columnas_a):
                valor += A[i][k] * B[k][j]

            fila_resultado.append(valor)

        resultado.append(fila_resultado)

    return resultado
