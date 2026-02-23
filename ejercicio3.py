import streamlit as st
import pandas as pd

def calcular_retorno(actividad, tasa, meses):
    """
    Calcula el retorno esperado de una actividad.
    Fórmula: Retorno = presupuesto × tasa × meses
    
    Args:
        actividad (dict): Diccionario con datos de la actividad
        tasa (float): Tasa de retorno (como decimal)
        meses (int): Número de meses
    
    Returns:
        float: Retorno esperado calculado
    """
    presupuesto = actividad.get('presupuesto', 0)
    retorno = presupuesto * tasa * meses
    return retorno


def mostrar_ejercicio3():
    """Renderiza el contenido del Ejercicio 3"""
    
    st.title("Ejercicio 3 - Funciones y Programación Funcional")
    st.subheader("Sistema de Cálculo de Retorno Esperado")
    st.markdown("---")

    if 'actividades' not in st.session_state or not st.session_state.actividades:
        st.warning("No hay actividades registradas.")
        st.info("Por favor, dirígete al **Ejercicio 2** para registrar actividades antes de calcular retornos.")
        
        if st.button("Crear actividades de ejemplo"):
            st.session_state.actividades = [
                {"nombre": "Campaña Digital", "tipo": "Marketing", "presupuesto": 5000.0, "gasto_real": 4500.0},
                {"nombre": "Desarrollo App", "tipo": "Desarrollo", "presupuesto": 10000.0, "gasto_real": 9500.0},
                {"nombre": "Capacitación", "tipo": "Recursos Humanos", "presupuesto": 3000.0, "gasto_real": 2800.0},
            ]
            st.success("Actividades de ejemplo creadas")
            st.rerun()
    
    else:
        st.markdown("### Actividades Disponibles")
        
        df_actividades = pd.DataFrame(st.session_state.actividades)
        st.dataframe(df_actividades, use_container_width=True, hide_index=True)
        
        st.markdown("---")

        st.markdown("### Parámetros de Cálculo de Retorno")
        
        col1, col2 = st.columns(2)
        
        with col1:
            tasa = st.slider(
                "Tasa de retorno (%):",
                min_value=0.0,
                max_value=100.0,
                value=10.0,
                step=0.5,
            )

            tasa_decimal = tasa / 100
            st.caption(f"Tasa como decimal: {tasa_decimal:.4f}")
        
        with col2:
            meses = st.number_input(
                "Número de meses:",
                min_value=1,
                max_value=120,
                value=12,
                step=1,
            )
        
        st.markdown("---")

        if st.button("Calcular Retorno Esperado", type="primary", use_container_width=True):
            
            st.markdown("### Resultados del Cálculo")

            with st.expander("Ver función calcular_retorno()"):
                st.code("""
def calcular_retorno(actividad, tasa, meses):
    '''
    Calcula el retorno esperado de una actividad.
    Fórmula: Retorno = presupuesto × tasa × meses
    '''
    presupuesto = actividad.get('presupuesto', 0)
    retorno = presupuesto * tasa * meses
    return retorno
                """, language="python")
            
            st.markdown("---")

            st.markdown("#### Aplicando programación funcional (map + lambda)")

            retornos = list(map(
                lambda actividad: {
                    'nombre': actividad['nombre'],
                    'tipo': actividad['tipo'],
                    'presupuesto': actividad['presupuesto'],
                    'retorno_esperado': calcular_retorno(actividad, tasa_decimal, meses)
                },
                st.session_state.actividades
            ))

            with st.expander("Ver código de map + lambda"):
                st.code("""
# Aplicar función con map y lambda
retornos = list(map(
    lambda actividad: {
        'nombre': actividad['nombre'],
        'tipo': actividad['tipo'],
        'presupuesto': actividad['presupuesto'],
        'retorno_esperado': calcular_retorno(actividad, tasa, meses)
    },
    actividades
))
                """, language="python")
            
            st.markdown("---")

            df_retornos = pd.DataFrame(retornos)

            df_retornos['roi_porcentaje'] = (df_retornos['retorno_esperado'] / df_retornos['presupuesto']) * 100
            
            st.markdown("#### Tabla de Retornos Esperados")
            st.dataframe(df_retornos, use_container_width=True, hide_index=True)

            st.markdown("---")
            st.markdown("#### Resumen General")
            
            total_presupuesto = df_retornos['presupuesto'].sum()
            total_retorno = df_retornos['retorno_esperado'].sum()
            roi_promedio = df_retornos['roi_porcentaje'].mean()
            
            col1, col2, col3, col4 = st.columns(4)
            
            with col1:
                st.metric(
                    "Presupuesto Total",
                    f"${total_presupuesto:,.2f}"
                )
            
            with col2:
                st.metric(
                    "Retorno Total",
                    f"${total_retorno:,.2f}"
                )
            
            with col3:
                st.metric(
                    "ROI Promedio",
                    f"{roi_promedio:.1f}%"
                )
            
            with col4:
                st.metric(
                    "Período",
                    f"{meses} meses"
                )

            st.markdown("---")
            st.markdown("#### Detalle por Actividad")
            
            for i, retorno in enumerate(retornos, 1):
                with st.expander(f" {i}. {retorno['nombre']} - {retorno['tipo']}"):
                    col1, col2, col3 = st.columns(3)
                    
                    with col1:
                        st.write("**Datos de entrada:**")
                        st.write(f"Presupuesto: ${retorno['presupuesto']:,.2f}")
                        st.write(f"Tasa: {tasa}%")
                        st.write(f"Meses: {meses}")
                    
                    with col2:
                        st.write("**Cálculo:**")
                        st.write(f"Retorno = {retorno['presupuesto']:,.2f} × {tasa_decimal:.4f} × {meses}")
                        st.write(f"Retorno = ${retorno['retorno_esperado']:,.2f}")
                    
                    with col3:
                        roi = (retorno['retorno_esperado'] / retorno['presupuesto']) * 100
                        st.write("**Resultados:**")
                        st.metric("Retorno Esperado", f"${retorno['retorno_esperado']:,.2f}")
                        st.metric("ROI", f"{roi:.1f}%")

            st.markdown("---")
            st.markdown("#### Comparación Visual")
            
            chart_data = pd.DataFrame({
                'Actividad': [r['nombre'] for r in retornos],
                'Presupuesto': [r['presupuesto'] for r in retornos],
                'Retorno Esperado': [r['retorno_esperado'] for r in retornos]
            })
            
            st.bar_chart(chart_data.set_index('Actividad'))