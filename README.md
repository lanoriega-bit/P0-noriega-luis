# P0 — Multiplicación de matrices

## Propósito

Este proyecto implementa una primera versión de `mimatmul(A, B)`, una función
para multiplicar matrices representadas mediante listas de Python. En etapas
posteriores se podrán agregar más casos, mediciones y comparaciones de rendimiento.

## Ambiente utilizado

- Sistema operativo: Windows
- Versión de Python: **Python 3.9.7**

## Crear y activar el ambiente virtual

Desde PowerShell, ubicado en la carpeta del proyecto:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Si PowerShell no permite activar el ambiente, use Símbolo del sistema:

```bat
.venv\Scripts\activate.bat
```

## Instalar dependencias

```powershell
python -m pip install -r requirements.txt
```

## Obtener la información del computador

```powershell
python src/system_info.py
```

El comando crea o actualiza:

```text
data/system_info.json
```

## Ejecutar las pruebas

```powershell
python -m pytest
```

## Estado actual

El ambiente y la estructura inicial del proyecto están configurados. Existe una
primera implementación ejecutable de `mimatmul`, una prueba inicial y un script
que guarda información básica del computador.
