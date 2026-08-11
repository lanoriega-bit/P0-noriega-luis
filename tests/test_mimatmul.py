import numpy as np
import pytest

from src.mimatmul import mimatmul


def test_multiplica_dos_matrices_2x2():
    A = [
        [1, 2],
        [3, 4],
    ]
    B = [
        [5, 6],
        [7, 8],
    ]

    assert mimatmul(A, B) == [
        [19, 22],
        [43, 50],
    ]


def test_multiplica_por_identidad_devuelve_la_original():
    A = [
        [2, 3],
        [5, 7],
    ]
    I = [
        [1, 0],
        [0, 1],
    ]

    assert mimatmul(A, I) == A


def test_multiplica_matrices_rectangulares():
    A = [
        [1, 2, 3],
        [4, 5, 6],
    ]
    B = [
        [7, 8],
        [9, 10],
        [11, 12],
    ]

    assert mimatmul(A, B) == [
        [58, 64],
        [139, 154],
    ]


def test_multiplica_matrices_rectangulares_inversas():
    A = [
        [1, 2],
        [3, 4],
        [5, 6],
    ]
    B = [
        [1, 2, 3],
        [4, 5, 6],
    ]

    assert mimatmul(A, B) == [
        [9, 12, 15],
        [19, 26, 33],
        [29, 40, 51],
    ]


def test_resultado_consistente_con_numpy():
    rng = np.random.default_rng(1234)
    A = rng.integers(-10, 10, size=(3, 4)).tolist()
    B = rng.integers(-10, 10, size=(4, 2)).tolist()

    resultado = np.array(mimatmul(A, B))

    assert np.array_equal(resultado, np.array(A) @ np.array(B))


def test_resultado_consistente_con_numpy_cuadradas():
    rng = np.random.default_rng(5678)
    A = rng.integers(-10, 10, size=(5, 5)).tolist()
    B = rng.integers(-10, 10, size=(5, 5)).tolist()

    resultado = np.array(mimatmul(A, B))

    assert np.array_equal(resultado, np.array(A) @ np.array(B))


def test_rechaza_dimensiones_incompatibles():
    A = [[1, 2, 3]]
    B = [[1, 2], [3, 4]]

    with pytest.raises(ValueError):
        mimatmul(A, B)
