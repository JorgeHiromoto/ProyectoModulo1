import streamlit as st
import pandas as pd
from clases import Actividad


def mostrar_ejercicio4():

    st.title("Ejercicio 4 - Programación Orientada a Objetos (POO)")
    st.subheader("Modelado de Actividades Financieras con Clases")
    st.markdown("---")

    if 'actividades' not in st.session_state or not st.session_state.actividades:
        st.warning("No hay actividades registradas.")
        st.info("Por favor, dirígete al **Ejercicio 2** para registrar actividades antes de convertirlas en objetos.")

        if st.button("Crear actividades de ejemplo"):
            st.session_state.actividades = [
                {"nombre": "Campaña Digital", "tipo": "Marketing", "presupuesto": 5000.0, "gasto_real": 4500.0},
                {"nombre": "Desarrollo App", "tipo": "Desarrollo", "presupuesto": 10000.0, "gasto_real": 11500.0},
                {"nombre": "Capacitación", "tipo": "Recursos Humanos", "presupuesto": 3000.0, "gasto_real": 2800.0},
                {"nombre": "Publicidad", "tipo": "Marketing", "presupuesto": 7000.0, "gasto_real": 7200.0},
            ]
            st.success("Actividades de ejemplo creadas")
            st.rerun()
    
    else:
        st.markdown("### Actividades Registradas (Diccionarios)")
        
        df_dict = pd.DataFrame(st.session_state.actividades)
        st.dataframe(df_dict, use_container_width=True, hide_index=True)
        
        st.markdown("---")

        st.markdown("### Conversión a Objetos POO")
        
        st.info("**Programación Orientada a Objetos:** Convertiremos cada diccionario en un objeto de la clase `Actividad`")
        
        if st.button("Convertir a Objetos y Analizar", type="primary", use_container_width=True):

            actividades_objetos = []
            
            for act_dict in st.session_state.actividades:

                actividad_obj = Actividad(
                    nombre=act_dict['nombre'],
                    tipo=act_dict['tipo'],
                    presupuesto=act_dict['presupuesto'],
                    gasto_real=act_dict['gasto_real']
                )
                actividades_objetos.append(actividad_obj)
            
            st.success(f"Se crearon {len(actividades_objetos)} objetos de la clase Actividad")
            
            st.markdown("---")

            st.markdown("### Análisis con Objetos POO")

            dentro_presupuesto = sum(1 for obj in actividades_objetos if obj.esta_en_presupuesto())
            fuera_presupuesto = len(actividades_objetos) - dentro_presupuesto
            
            col1, col2, col3 = st.columns(3)
            
            with col1:
                st.metric("Total Actividades", len(actividades_objetos))
            
            with col2:
                st.metric("Dentro del Presupuesto", dentro_presupuesto)
            
            with col3:
                st.metric("Fuera del Presupuesto", fuera_presupuesto)
            
            st.markdown("---")

            st.markdown("### Información Detallada de Cada Objeto")
            
            for i, actividad_obj in enumerate(actividades_objetos, 1):
                with st.expander(f"Objeto {i}: {actividad_obj.nombre}"):

                    st.text(actividad_obj.mostrar_info())
                    
                    st.markdown("---")

                    col1, col2, col3 = st.columns(3)
                    
                    with col1:
                        st.write("**Métodos del objeto:**")
                        st.write(f"• `esta_en_presupuesto()`: {actividad_obj.esta_en_presupuesto()}")
                        st.write(f"• `calcular_diferencia()`: ${actividad_obj.calcular_diferencia():,.2f}")
                        st.write(f"• `calcular_porcentaje_uso()`: {actividad_obj.calcular_porcentaje_uso():.1f}%")
                    
                    with col2:
                        st.write("**Atributos del objeto:**")
                        st.write(f"• `nombre`: {actividad_obj.nombre}")
                        st.write(f"• `tipo`: {actividad_obj.tipo}")
                        st.write(f"• `presupuesto`: ${actividad_obj.presupuesto:,.2f}")
                        st.write(f"• `gasto_real`: ${actividad_obj.gasto_real:,.2f}")
                    
                    with col3:
                        st.write("**Evaluación:**")

                        if actividad_obj.esta_en_presupuesto():
                            st.success("DENTRO DEL PRESUPUESTO")
                            saldo = actividad_obj.calcular_diferencia()
                            st.info(f"Saldo disponible: ${saldo:,.2f}")
                        else:
                            st.warning("PRESUPUESTO EXCEDIDO")
                            excedente = abs(actividad_obj.calcular_diferencia())
                            st.error(f"Sobregasto: ${excedente:,.2f}")

                    st.markdown("---")
                    st.caption(f"**Representación del objeto:** `{repr(actividad_obj)}`")
            
            st.markdown("### Tabla de Resultados (usando métodos de objetos)")

            datos_tabla = []
            for obj in actividades_objetos:
                datos_tabla.append({
                    'Nombre': obj.nombre,
                    'Tipo': obj.tipo,
                    'Presupuesto': f"${obj.presupuesto:,.2f}",
                    'Gasto Real': f"${obj.gasto_real:,.2f}",
                    'Diferencia': f"${obj.calcular_diferencia():,.2f}",
                    'Uso (%)': f"{obj.calcular_porcentaje_uso():.1f}%",
                    'En Presupuesto': 'Correcto' if obj.esta_en_presupuesto() else 'Incorrecto'
                })
            
            df_objetos = pd.DataFrame(datos_tabla)
            st.dataframe(df_objetos, use_container_width=True, hide_index=True)