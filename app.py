import streamlit as st
from datetime import datetime
import time
import random

st.set_page_config(layout="centered")

# ====== FONDO OSCURO ======
st.markdown("""
<style>
.stApp {
    background-color: #0b1320;
}

/* Flores cayendo */
.flower {
    position: fixed;
    top: -10px;
    font-size: 20px;
    animation: fall linear infinite;
}

@keyframes fall {
    to {
        transform: translateY(110vh);
        opacity: 0;
    }
}
</style>
""", unsafe_allow_html=True)

# ====== FLORES ======
for _ in range(20):
    left = random.randint(0, 100)
    duration = random.randint(6, 12)
    st.markdown(
        f"<div class='flower' style='left:{left}%; animation-duration:{duration}s;'>🌻</div>",
        unsafe_allow_html=True
    )

# ====== CONTADOR ======
fecha_inicio = datetime(2019, 10, 9, 0, 0, 0)
ahora = datetime.now()
delta = ahora - fecha_inicio

dias = delta.days
horas, r = divmod(delta.seconds, 3600)
minutos, segundos = divmod(r, 60)

# ====== CONTENIDO SIMPLE ======
st.markdown("<h1 style='text-align:center; color:white;'>Para el amor de mi vida 🌻</h1>", unsafe_allow_html=True)

st.markdown(
    "<p style='text-align:center; font-size:20px; color:white;'>"
    "Si pudiera elegir un lugar seguro,<br>"
    "sería a tu lado. ¿Quieres ser mi San Valentín? 🌻"
    "</p>",
    unsafe_allow_html=True
)

st.image("arbol_corazon.png", use_container_width=True)

st.markdown(
    f"<p style='text-align:center; font-size:18px; color:white;'>"
    f"Mi amor por ti comenzó hace:<br><br>"
    f"🌻 <b>{dias}</b> días<br>"
    f"🌻 <b>{horas}</b> horas<br>"
    f"🌻 <b>{minutos}</b> minutos<br>"
    f"🌻 <b>{segundos}</b> segundos"
    "</p>",
    unsafe_allow_html=True
)

time.sleep(1)
st.rerun()
