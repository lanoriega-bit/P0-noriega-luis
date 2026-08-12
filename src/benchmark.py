"""Benchmark de mimatmul frente a NumPy (A @ B).

Genera data/benchmark_results.csv con el tiempo de cada repetición y
figures/benchmark.png con el tiempo promedio por método y tamaño.
"""

import csv
import sys
import time
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.mimatmul import mimatmul

TAMANOS = [50, 100, 150, 200]
REPETICIONES = 3
SEMILLA = 12345


def generar_matrices(tamano):
    """Genera dos matrices cuadradas float64 con una semilla fija."""
    rng = np.random.default_rng(SEMILLA)
    A = rng.random((tamano, tamano))
    B = rng.random((tamano, tamano))
    return A, B


def medir(funcion, *argumentos):
    """Mide el tiempo de una llamada con time.perf_counter()."""
    inicio = time.perf_counter()
    funcion(*argumentos)
    return time.perf_counter() - inicio


def graficar(tamanos, promedios_mimatmul, promedios_numpy, ruta_png):
    """Genera el gráfico con el tiempo promedio por método y tamaño."""
    ruta_png.parent.mkdir(parents=True, exist_ok=True)

    plt.figure(figsize=(8, 5))
    plt.plot(tamanos, promedios_mimatmul, marker="o", label="mimatmul")
    plt.plot(tamanos, promedios_numpy, marker="o", label="NumPy")

    plt.title("Comparación de mimatmul vs NumPy")
    plt.xlabel("Tamaño de la matriz")
    plt.ylabel("Tiempo de ejecución (segundos)")
    plt.legend()
    plt.grid(True)

    plt.savefig(ruta_png, dpi=200)
    plt.close()


def main():
    """Ejecuta el benchmark, guarda el CSV y genera el gráfico."""
    raiz_proyecto = Path(__file__).resolve().parents[1]
    ruta_csv = raiz_proyecto / "data" / "benchmark_results.csv"
    ruta_png = raiz_proyecto / "figures" / "benchmark.png"
    ruta_csv.parent.mkdir(parents=True, exist_ok=True)

    promedios_mimatmul = []
    promedios_numpy = []

    with ruta_csv.open("w", newline="", encoding="utf-8") as archivo:
        escritor = csv.writer(archivo)
        escritor.writerow(["metodo", "tamano", "repeticion", "tiempo_segundos"])

        for tamano in TAMANOS:
            A, B = generar_matrices(tamano)
            lista_a, lista_b = A.tolist(), B.tolist()

            resultado_mio = np.array(mimatmul(lista_a, lista_b))
            if not np.allclose(resultado_mio, A @ B):
                raise RuntimeError(
                    f"Los resultados de mimatmul y NumPy difieren "
                    f"para matrices de tamaño {tamano}."
                )

            print(f"\nTamaño {tamano} x {tamano}")

            medir(mimatmul, lista_a, lista_b)
            medir(np.matmul, A, B)

            tiempos_mimatmul = []
            tiempos_numpy = []

            for repeticion in range(1, REPETICIONES + 1):
                tiempo_mio = medir(mimatmul, lista_a, lista_b)
                tiempo_numpy = medir(np.matmul, A, B)

                tiempos_mimatmul.append(tiempo_mio)
                tiempos_numpy.append(tiempo_numpy)

                escritor.writerow(
                    ["mimatmul", tamano, repeticion, round(tiempo_mio, 8)]
                )
                escritor.writerow(
                    ["numpy", tamano, repeticion, round(tiempo_numpy, 8)]
                )

            print("  mimatmul: " + " | ".join(
                f"rep {i} = {tiempo:.4f} s"
                for i, tiempo in enumerate(tiempos_mimatmul, start=1)
            ))
            print("  numpy:    " + " | ".join(
                f"rep {i} = {tiempo:.6f} s"
                for i, tiempo in enumerate(tiempos_numpy, start=1)
            ))

            promedios_mimatmul.append(sum(tiempos_mimatmul) / REPETICIONES)
            promedios_numpy.append(sum(tiempos_numpy) / REPETICIONES)

    graficar(TAMANOS, promedios_mimatmul, promedios_numpy, ruta_png)

    print(f"\nResultados guardados en: {ruta_csv}")
    print(f"Gráfico guardado en: {ruta_png}")


if __name__ == "__main__":
    main()
