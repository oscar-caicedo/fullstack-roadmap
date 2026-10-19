import json
from pathlib import Path

RUTA_ARCHIVO = Path(__file__).parent / "tareas.json"


def cargar_tareas():
    if not RUTA_ARCHIVO.exists():
        return []

    try:
        with RUTA_ARCHIVO.open("r", encoding="utf-8") as archivo:
            return json.load(archivo)
    except json.JSONDecodeError as error:
        raise ValueError("El archivo tareas.json tiene contenido inválido.") from error     


def guardar_tareas(tareas):
    with RUTA_ARCHIVO.open("w", encoding="utf-8") as archivo:
        json.dump(tareas, archivo, ensure_ascii=False, indent=4)