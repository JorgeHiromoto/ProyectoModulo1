import streamlit as st
from datetime import datetime
from ejercicio1 import mostrar_ejercicio1
from ejercicio2 import mostrar_ejercicio2
from ejercicio3 import mostrar_ejercicio3
from ejercicio4 import mostrar_ejercicio4


st.set_page_config(
    page_title="Módulo 1 - Proyecto Integrador",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.sidebar.title("Navegación")
st.sidebar.markdown("---")

menu = st.sidebar.selectbox(
    "Selecciona una sección:",
    ["Home", "Ejercicio 1", "Ejercicio 2", "Ejercicio 3", "Ejercicio 4"]
)

if menu == "Home":
    st.title("Trabajo Práctico – Módulo 1 – Fundamentos de Programación")
    st.markdown("---")
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.write("""
## Información:
**Nombre:** Jorge Fabian Hiromoto Coronel\n
**Curso:** Especialización en Python for Analytics - Edición - 55\n
**Año:** 2026\n
**Objetivo:** Demostrar mis conocimientos aprendidos en clase\n
**Lista de tecnologias:** Python, Streamlit, HTML, Git\n
""")
    
    with col2:
        st.info(f"""
        **Fecha:** {datetime.now().strftime("%d/%m/%Y")}
        
        **Hora:** {datetime.now().strftime("%H:%M:%S")}
        
        **Web:** Streamlit
        
        **Python:** 3.9.6
        """)


elif menu == "Ejercicio 1":
    mostrar_ejercicio1()

elif menu == "Ejercicio 2":
    mostrar_ejercicio2()

elif menu == "Ejercicio 3":
    mostrar_ejercicio3()

elif menu == "Ejercicio 4":
    mostrar_ejercicio4()

st.markdown("---")
st.markdown("""
<div style='text-align: center; color: gray;'>
    <p>Proyecto Integrador - Módulo 1 | Jorge Hiromoto | Python</p>
    <p>© 2026 - Conceptos Fundamentales de Python©</p>
</div>
""", unsafe_allow_html=True)
