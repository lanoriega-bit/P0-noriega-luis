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


def test_rechaza_dimensiones_incompatibles():
    A = [[1, 2, 3]]
    B = [[1, 2], [3, 4]]

    with pytest.raises(ValueError):
        mimatmul(A, B)
