# P0 — Multiplicación de matrices

## Propósito

Este proyecto implementa `mimatmul(A, B)`, una función que multiplica matrices
representadas como listas de Python usando ciclos explícitos. Incluye pruebas
automáticas, un benchmark que compara el desempeño de `mimatmul` contra NumPy y
un gráfico final con los resultados medidos en este equipo.

## Ambiente reproducible

Desde PowerShell, los comandos para reproducir el ambiente y el proyecto son:

```powershell
git clone https://github.com/lanoriega-bit/P0-noriega-luis.git
cd P0-noriega-luis
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m pytest
python src/benchmark.py
```

Si PowerShell no permite activar el ambiente, use Símbolo del sistema:

```bat
.venv\Scripts\activate.bat
```

Al ejecutar `python src/benchmark.py` se generan o actualizan
`data/benchmark_results.csv` y `figures/benchmark.png`.

## Características del computador

La siguiente tabla proviene de `data/system_info.json`, que se genera con
`python src/system_info.py`:

| Característica | Valor |
|---|---|
| Sistema operativo | Windows 10 (build 26200) |
| Arquitectura | AMD64 |
| Versión de Python | 3.9.7 |
| Procesador | AMD64 Family 23 Model 96 Stepping 1, AuthenticAMD |
| Núcleos físicos | 8 |
| Procesadores lógicos | 8 |
| RAM total | 7.36 GB |
| GPU | AMD Radeon(TM) Graphics |

## Implementación de mimatmul

`mimatmul(A, B)` se implementa en `src/mimatmul.py`:

- usa tres ciclos explícitos de Python (filas de A, columnas de B y
  recorrido interno para acumular el producto);
- funciona con matrices cuadradas y rectangulares;
- valida que las matrices sean rectangulares y que sus dimensiones sean
  compatibles, lanzando un `ValueError` cuando no lo son;
- no utiliza NumPy internamente (`A @ B`, `np.matmul`, `np.dot` ni
  `np.einsum`).

## Pruebas automáticas

Las pruebas en `tests/test_mimatmul.py` cubren:

- un caso conocido (2x2);
- matrices cuadradas, incluida la multiplicación por la identidad;
- matrices rectangulares en ambas orientaciones;
- comparación de resultados contra NumPy con matrices aleatorias;
- rechazo de dimensiones incompatibles.

Se ejecutan con:

```powershell
python -m pytest
```

## Benchmark

`src/benchmark.py` compara `mimatmul` contra NumPy usando `A @ B` sobre
matrices cuadradas `float64`. Para cada uno de los tamaños 50, 100, 150 y
200, realiza 3 repeticiones por método, precedidas de una ejecución de
calentamiento. Mide con `time.perf_counter()` y guarda cada repetición en
`data/benchmark_results.csv`. Antes de medir, verifica que los resultados de
`mimatmul` y NumPy coincidan con `np.allclose`.

Tiempos promedio de las 3 repeticiones (datos reales del CSV actual):

| Tamaño | mimatmul (s) | NumPy (s) |
|---|---|---|
| 50 | 0.015132 | 0.000059 |
| 100 | 0.113705 | 0.000378 |
| 150 | 0.381832 | 0.000592 |
| 200 | 0.926879 | 0.000627 |

![Gráfico del benchmark](figures/benchmark.png)

## Preguntas de rendimiento

- **Uso de CPU durante mimatmul:** hay 8 procesadores lógicos. Durante
  `mimatmul`, el uso total observado estuvo alrededor de 15%. Esto es
  consistente con una ejecución principalmente de un hilo/núcleo, aunque
  Windows puede mover el hilo entre procesadores lógicos.
- **Uso de CPU durante NumPy:** su ejecución fue tan rápida que no fue posible
  determinar visualmente en el Administrador de tareas si usaba uno o varios
  núcleos. Esta es una limitación de la observación, no se afirma nada más.
- **Por qué NumPy es mucho más rápido:** realiza las operaciones con código
  compilado y rutinas optimizadas, evitando el overhead de los ciclos de
  Python.
- **Por qué las repeticiones no dan exactamente el mismo tiempo:** influyen
  los procesos del sistema operativo, la planificación de CPU, las cachés, las
  variaciones de frecuencia y otros procesos en segundo plano.
- **RAM observada:** aproximadamente 6.8 GB en uso y 588 MB disponibles de
  aproximadamente 7.4 GB utilizables.
- **Límite estimado de tamaño:** para una multiplicación que mantenga A, B y
  resultado simultáneamente como `float64`, con 588 MB libres la estimación
  teórica del orden máximo es aproximadamente 5000x5000, pero en la práctica
  se debe usar un tamaño menor para dejar margen al sistema y al resto del
  programa.
- **GPU:** AMD Radeon(TM) Graphics; se observó aproximadamente 3-6% de uso
  general y prácticamente 0% en cómputo. No hay evidencia de que este
  benchmark esté utilizando la GPU para realizar la multiplicación.

## Uso de OpenCode

- **¿Qué parte realizó correctamente el agente?** El agente ayudó a agregar
  pruebas, completar el benchmark y generar el gráfico manteniendo cambios
  acotados.
- **¿Qué parte tuvo que corregir o modificar?** OpenCode se ejecutó desde WSL
  y no pudo utilizar directamente el ambiente virtual de Windows. Por eso las
  pruebas y benchmarks finales se ejecutaron y verificaron manualmente desde
  PowerShell con `.venv`.
- **¿Qué archivo comprende mejor después del proyecto?** `src/mimatmul.py`,
  porque su lógica de multiplicación mediante tres ciclos y validación de
  dimensiones es directa.
- **¿Qué parte del código todavía resulta menos clara?** `src/benchmark.py`,
  particularmente la medición repetida de tiempos, generación del CSV y
  procesamiento de datos para el gráfico.

## Estado final

El proyecto completo incluye la implementación de `mimatmul`, sus pruebas
automáticas (7, todas pasan), el script de benchmark, el CSV con los tiempos
individuales de cada repetición y el gráfico comparativo `figures/benchmark.png`.
