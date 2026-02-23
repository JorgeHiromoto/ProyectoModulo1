import streamlit as st
import pandas as pd

def mostrar_ejercicio2():
    
    st.title("📋 Ejercicio 2 - Listas y Diccionarios")
    st.subheader("Sistema de Registro de Actividades Financieras")
    st.markdown("---")

    if 'actividades' not in st.session_state:
        st.session_state.actividades = []
    

    st.markdown("### Registrar Nueva Actividad")
    
    col1, col2 = st.columns(2)
    
    with col1:
        nombre_actividad = st.text_input(
            "Nombre de la actividad:",
        )
        
        tipo_actividad = st.selectbox(
            "Tipo de actividad:",
            ["--Seleccionar--", "Marketing", "Desarrollo", "Operaciones", "Recursos Humanos", "Ventas", "Otro"],
        )
    
    with col2:
        presupuesto = st.number_input(
            "Presupuesto asignado:",
            min_value=0.0,
            max_value=1000000.0,
            value=0.0,
            step=1.0,
        )
        
        gasto_real = st.number_input(
            "Gasto real:",
            min_value=0.0,
            max_value=1000000.0,
            value=0.0,
            step=1.0,
        )
    
    if st.button("Agregar Actividad", type="primary", use_container_width=True):
        if nombre_actividad and tipo_actividad != "--Seleccionar--":
            nueva_actividad = {
                "nombre": nombre_actividad,
                "tipo": tipo_actividad,
                "presupuesto": presupuesto,
                "gasto_real": gasto_real
            }

            st.session_state.actividades.append(nueva_actividad)
            st.success(f"Actividad '{nombre_actividad}' agregada exitosamente!")
            st.rerun()
        else:
            st.error("Por favor completa todos los campos obligatorios")
    
    st.markdown("---")
    
    if st.session_state.actividades:
        st.markdown("### Actividades Registradas")

        df_actividades = pd.DataFrame(st.session_state.actividades)

        df_actividades['diferencia'] = df_actividades['presupuesto'] - df_actividades['gasto_real']

        df_actividades['estado'] = df_actividades.apply(
            lambda row: 'Dentro del presupuesto' if row['gasto_real'] <= row['presupuesto'] else '⚠️ Presupuesto excedido',
            axis=1
        )

        st.dataframe(
            df_actividades,
            use_container_width=True,
            hide_index=True
        )

        st.markdown("---")
        st.markdown("### Resumen General")
        
        total_presupuesto = sum(act['presupuesto'] for act in st.session_state.actividades)
        total_gasto = sum(act['gasto_real'] for act in st.session_state.actividades)
        diferencia_total = total_presupuesto - total_gasto
        
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric(
                "Total Actividades",
                len(st.session_state.actividades)
            )
        
        with col2:
            st.metric(
                "Presupuesto Total",
                f"${total_presupuesto:,.2f}"
            )
        
        with col3:
            st.metric(
                "Gasto Total",
                f"${total_gasto:,.2f}"
            )
        
        with col4:
            st.metric(
                "Saldo",
                f"${diferencia_total:,.2f}",
            )
        
        st.markdown("---")
        st.markdown("### Análisis por Actividad")

        for i, actividad in enumerate(st.session_state.actividades, 1):
            with st.expander(f"{i}. {actividad['nombre']} - {actividad['tipo']}"):
                col1, col2, col3 = st.columns(3)
                
                with col1:
                    st.write(f"**Presupuesto:** ${actividad['presupuesto']:,.2f}")
                    st.write(f"**Gasto Real:** ${actividad['gasto_real']:,.2f}")
                
                with col2:
                    diferencia = actividad['presupuesto'] - actividad['gasto_real']
                    st.write(f"**Diferencia:** ${abs(diferencia):,.2f}")
                    
                    if actividad['presupuesto'] > 0:
                        porcentaje = (actividad['gasto_real'] / actividad['presupuesto']) * 100
                        st.write(f"**Uso del presupuesto:** {porcentaje:.1f}%")
                    else:
                        st.write("**Uso del presupuesto:** N/A")
                
                with col3:
                    if actividad['gasto_real'] <= actividad['presupuesto']:
                        st.success("**DENTRO DEL PRESUPUESTO**")
                        if diferencia > 0:
                            st.info(f"Saldo disponible: ${diferencia:,.2f}")
                    else:
                        st.warning("**PRESUPUESTO EXCEDIDO**")
                        st.error(f"Sobregasto: ${abs(diferencia):,.2f}")
        
