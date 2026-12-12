# Proyecto final · Radiografías

¿Sirve un modelo para ordenar la lectura de placas de tórax pediátricas en urgencias? Taller en Ciencia de Datos y Aprendizaje Automático, UNAL Manizales, 2026-II. Jabes E. Monroy B.

| Archivo | Qué es |
|---|---|
| `p05_radiografias.ipynb` | El cuaderno, con las salidas guardadas |
| `congelar_datos.py` | Baja el dato y lo congela en `radiografias_congeladas.csv`, o revisa que no haya cambiado |
| `radiografias_congeladas.csv` | La lista congelada de las 5.856 placas |
| `requirements.txt` | Dependencias para correr fuera de Colab |

## Cómo correrlo

- **En Colab:** abre `p05_radiografias.ipynb` con el botón «Open in Colab» y ejecuta todo. El cuaderno baja solo el dato y las herramientas del curso.
- **Desde un clon limpio:** `pip install -r requirements.txt`, luego `python congelar_datos.py` para comprobar el dato, y después abre el cuaderno.

Dato: Kermany, D., Zhang, K. y Goldbaum, M. (2018). *Labeled Optical Coherence Tomography (OCT) and Chest X-Ray Images for Classification* (versión 2). Mendeley Data. https://doi.org/10.17632/rscbjbr9sj.2 (CC BY 4.0).
