import streamlit as st


def mostrar_ejercicio1():
    
    st.title("Ejercicio 1 - Variables y Condicionales")
    st.subheader("Verificador de Presupuesto")
    st.markdown("---")

    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("#### Ingrese el Presupuesto")
        presupuesto = st.number_input(
            "Presupuesto disponible:",
            min_value=0.0,
            max_value=9999999.0,
            value=1000.0,
            step=1.0,
        )
    
    with col2:
        st.markdown("#### Ingrese el Gasto")
        gasto = st.number_input(
            "Gasto realizado:",
            min_value=0.0,
            max_value=9999999.0,
            value=500.0,
            step=1.0,
        )
    
    st.markdown("---")
    
    if st.button("Calcular", type="primary", use_container_width=True):
        
        if gasto <= presupuesto:

            st.success("El gasto está dentro del presupuesto")
            
            diferencia = presupuesto - gasto
            porcentaje_usado = (gasto / presupuesto * 100) if presupuesto > 0 else 0
            
            col1, col2, col3 = st.columns(3)
            
            with col1:
                st.metric(
                    label="Presupuesto Total",
                    value=f"${presupuesto:,.2f}"
                )
            
            with col2:
                st.metric(
                    label="Gasto Realizado",
                    value=f"${gasto:,.2f}"
                )
            
            with col3:
                st.metric(
                    label="Saldo Disponible",
                    value=f"${diferencia:,.2f}",
                    
                )
            
            st.write(f"**Diferencia:** Tienes ${diferencia:,.2f} disponibles del presupuesto")
            
            
        else:

            st.warning("El presupuesto excedió")
            
            excedente = gasto - presupuesto
            porcentaje_excedido = (excedente / presupuesto * 100) if presupuesto > 0 else 0
            
            col1, col2, col3 = st.columns(3)
            
            with col1:
                st.metric(
                    label="Presupuesto Total",
                    value=f"${presupuesto:,.2f}"
                )
            
            with col2:
                st.metric(
                    label="Gasto Realizado",
                    value=f"${gasto:,.2f}"
                )
            
            with col3:
                st.metric(
                    label="Excedente",
                    value=f"${excedente:,.2f}",
                    delta=f"-{porcentaje_excedido:.1f}%",
                    delta_color="inverse"
                )
            
            st.write(f"**Diferencia:** Has excedido el presupuesto por ${excedente:,.2f}")