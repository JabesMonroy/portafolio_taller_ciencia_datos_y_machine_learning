"""Tablero del proyecto final · Radiografías.

Para verlo en tu computador:   streamlit run tablero.py
El tablero no descarga ni modela nada. Lee datos_tablero.csv, que guarda el cuaderno
p05_radiografias.ipynb (sección 4.4): el puntaje que el modelo le dio a cada placa de
validación y de prueba. Así el tablero y el cuaderno dicen lo mismo.
"""
from pathlib import Path

import pandas as pd
import streamlit as st

TITULO = "Radiografías: ¿qué placas leer primero en urgencias?"
PARA_QUIEN = "Para la directora médica del hospital pediátrico."
DECISION = [
    "Qué recomiendo: usar el modelo solo para ordenar la fila de placas pendientes, con la sensibilidad exigida de 95 %, y nunca para descartar a un niño: todas las placas se siguen leyendo.",
    "Por qué: en placas que el modelo no vio al entrenar, mandó al frente a 97 de cada 100 niños con neumonía, y de las placas que pasaron al frente, 87 de cada 100 eran neumonía.",
    "Qué tan seguro estoy y qué lo cambiaría: la sensibilidad es firme, pero el modelo adelanta a 1 de cada 4 niños sanos y en parte se apoya en marcas de la placa; con adultos, otros equipos o una sala con menos neumonías no lo usaría sin validarlo antes con placas de ese lugar.",
]
FUENTE = "Kermany, Zhang y Goldbaum (2018), Mendeley Data, CC BY 4.0. Regresión logística sobre ResNet18. Elaboración propia."

st.set_page_config(page_title=TITULO, layout="wide")


@st.cache_data
def cargar():
    return pd.read_csv(Path(__file__).parent / "datos_tablero.csv")


datos = cargar()
validacion = datos[datos["parte"] == "validación"]
prueba = datos[datos["parte"] == "prueba"]

st.title(TITULO)
st.caption(PARA_QUIEN)

# Las dos opciones que puede cambiar la directora
st.sidebar.header("Opciones")
exigencia = st.sidebar.slider("Sensibilidad exigida (%)", 80, 99, 95,
                              help="De cada 100 niños con neumonía, cuántos deben pasar al frente de la fila.")
prevalencia = st.sidebar.slider("Niños con neumonía en la sala (%, supuesto)", 5, 70, 63,
                                help="En la prueba fue 63 %. En una sala real seguramente es menor.")

# El umbral se escoge en validación, como en la sección 4.1 del cuaderno:
# el puntaje más alto que todavía deja pasar al frente la sensibilidad exigida.
puntajes_neumonia = validacion.loc[validacion["neumonia"] == 1, "puntaje"]
umbral = 0.0
for u in sorted(validacion["puntaje"].unique()):
    if (puntajes_neumonia >= u).mean() >= exigencia / 100:
        umbral = u

# La regla se aplica tal cual a la prueba
al_frente = prueba["puntaje"] >= umbral
enfermo = prueba["neumonia"] == 1
sensibilidad = (al_frente & enfermo).sum() / enfermo.sum()
especificidad = (~al_frente & ~enfermo).sum() / (~enfermo).sum()
vpp = sensibilidad * prevalencia / 100 / (sensibilidad * prevalencia / 100 + (1 - especificidad) * (1 - prevalencia / 100))

uno, dos, tres = st.columns(3)
uno.metric("Niños con neumonía que pasan al frente", f"{sensibilidad * 100:.1f} %".replace(".", ","))
dos.metric("Niños sanos que se quedan en su turno", f"{especificidad * 100:.1f} %".replace(".", ","))
tres.metric("Placas del frente que son neumonía (con tu supuesto)", f"{vpp * 100:.0f} %")
st.caption(f"Umbral escogido en validación: {umbral:.3f}".replace(".", ",") + ". Toda placa con ese puntaje o más pasa al frente.")

st.subheader("De cada 100 niños de la prueba")
grupos = pd.Series({
    "neumonía al frente": (al_frente & enfermo).mean() * 100,
    "neumonía esperando su turno": (~al_frente & enfermo).mean() * 100,
    "sano adelantado": (al_frente & ~enfermo).mean() * 100,
    "sano en su turno": (~al_frente & ~enfermo).mean() * 100,
})
st.bar_chart(grupos.round(1), horizontal=True)
st.write(f"Con {exigencia} % de sensibilidad exigida, de cada 100 niños de la prueba **{grupos.iloc[1]:.0f} con neumonía esperan su turno** "
         f"y **{grupos.iloc[2]:.0f} sanos se adelantan** sin necesidad. Ninguna placa deja de leerse: la regla solo cambia el orden.")

st.subheader("La decisión en tres frases")
for frase in DECISION:
    st.markdown(f"- {frase}")

with st.expander("Ver la tabla de la prueba"):
    st.dataframe(prueba.assign(pasa_al_frente=al_frente))

st.caption(f"Fuente: {FUENTE}")
