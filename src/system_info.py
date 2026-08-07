"""Obtiene información básica del computador y la guarda como JSON."""

import json
import platform
from pathlib import Path

import psutil


def obtener_informacion():
    """Retorna información básica del sistema en un diccionario."""
    return {
        "sistema_operativo": platform.platform(),
        "arquitectura": platform.machine() or "No disponible",
        "version_python": platform.python_version(),
        "modelo_procesador": platform.processor() or "No disponible",
        "nucleos_fisicos": psutil.cpu_count(logical=False),
        "procesadores_logicos": psutil.cpu_count(logical=True),
        "memoria_ram_total_gb": round(
            psutil.virtual_memory().total / (1024 ** 3), 2
        ),
    }


def main():
    """Genera el archivo data/system_info.json."""
    raiz_proyecto = Path(__file__).resolve().parents[1]
    ruta_salida = raiz_proyecto / "data" / "system_info.json"
    ruta_salida.parent.mkdir(parents=True, exist_ok=True)

    informacion = obtener_informacion()

    with ruta_salida.open("w", encoding="utf-8") as archivo:
        json.dump(informacion, archivo, ensure_ascii=False, indent=2)

    print(f"Información guardada en: {ruta_salida}")


if __name__ == "__main__":
    main()
