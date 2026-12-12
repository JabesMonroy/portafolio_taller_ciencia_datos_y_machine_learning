# Congela el dato del proyecto Radiografías.
#
# La primera vez baja las placas con las herramientas del curso (en la versión fija c78da6b)
# y guarda en radiografias_congeladas.csv la lista de placas con el peso de cada archivo original.
# Las veces siguientes vuelve a bajar el dato y revisa que sea idéntico a la lista guardada.
#
# Uso:  python congelar_datos.py

import hashlib
import pathlib
import subprocess
import sys

carpeta = pathlib.Path(__file__).resolve().parent
curso = pathlib.Path.home() / "taller-cd-ml-2026-2"     # fuera del repositorio, para no subirlo a GitHub
if not curso.exists():
    subprocess.run(["git", "clone", "-q", "https://github.com/cmorregof/taller-cd-ml-2026-2.git", str(curso)], check=True)
    subprocess.run(["git", "-C", str(curso), "checkout", "-q", "c78da6b"], check=True)
sys.path.insert(0, str(curso))

from taller import descargar

columnas = ["archivo", "particion_original", "clase", "tipo", "paciente", "bytes_original"]
tabla = descargar("radiografias")[columnas]
texto = tabla.to_csv(index=False)
huella = hashlib.md5(texto.encode("utf-8")).hexdigest()

congelada = carpeta / "radiografias_congeladas.csv"
if not congelada.exists():
    congelada.write_text(texto, encoding="utf-8")
    print(f"Dato congelado: {len(tabla)} placas | huella MD5 de la lista: {huella}")
else:
    guardada = congelada.read_text(encoding="utf-8")
    if hashlib.md5(guardada.encode("utf-8")).hexdigest() == huella:
        print(f"El dato bajado hoy es idéntico al congelado: {len(tabla)} placas | huella MD5: {huella}")
    else:
        print("El dato bajado hoy NO coincide con el congelado. Revisa la fuente antes de seguir.")
        sys.exit(1)
