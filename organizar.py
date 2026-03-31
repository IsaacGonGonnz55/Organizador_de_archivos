import os
from pathlib import Path

carpeta_objetivo = Path(__file__).resolve().parent / "Pruebas"

categorias = {
    "Imagenes": [".png", ".jpg", ".jpeg", ".gif"],
    "Documentos": [".pdf", ".docx", ".txt", ".xlsx"],
    "Videos": [".mp4", ".avi", ".mkv"],
    "Musica": [".mp3", ".wav"],

}

categorias_categorias_predeterminadas = ["Otros"]

extension_a_categoria = {}

for categoria, exts in categorias.items():

    for ext in exts:

        extension_a_categoria[ext.lower()] = categoria

archivos = [ruta for ruta in carpeta_objetivo.iterdir() if ruta.is_file()]

for archivo in archivos:

    ext = archivo.suffix.lower()

    categoria = extension_a_categoria.get(ext, "Otros")

    destino_dir = carpeta_objetivo / categoria

    destino_dir.mkdir(exist_ok=True)

    archivo.rename(destino_dir / archivo.name)

    print(f"Movido {archivo.name} a {categoria}/")

    
            