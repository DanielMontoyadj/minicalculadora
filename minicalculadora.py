import streamlit as st
import pandas as pd

st.title("Calculadora Inteligente de Gasto Universitario")

if "data" not in st.session_state:
    st.session_state.data = pd.DataFrame(
        columns=["Ingreso Mensual", "Gasto Mensual", "Balance"]
    )

with st.form("form_gastos"):
    ingreso = st.number_input("Ingreso mensual", min_value=0.0)
    gasto = st.number_input("Gasto mensual", min_value=0.0)
    enviar = st.form_submit_button("Calcular")

if enviar:
    balance = ingreso - gasto

    nueva_fila = {
        "Ingreso Mensual": ingreso,
        "Gasto Mensual": gasto,
        "Balance": balance
    }

    st.session_state.data = pd.concat(
        [st.session_state.data, pd.DataFrame([nueva_fila])],
        ignore_index=True
    )

    if balance < 0:
        st.warning("Estás gastando más de lo que ingresas")
    elif balance == 0:
        st.info("Gastas exactamente lo que ganas")
    else:
        st.success(f"Puedes ahorrar L {balance:.2f}")

st.subheader("Historial de Cálculos")
st.dataframe(st.session_state.data)
