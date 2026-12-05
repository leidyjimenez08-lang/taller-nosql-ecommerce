import streamlit as st
import joblib
import pandas as pd

st.set_page_config(page_title="Predictor de Órdenes E-Commerce", page_icon="🛒", layout="centered")

artifact = joblib.load('modelo_taller.joblib')
model = artifact['model']
scaler = artifact['scaler']
encoder_columns = artifact['encoder_columns']
target_column = artifact['target_column']

st.title('🛒 Sistema Predictivo de Estado de Órdenes (Supervisado)')
st.write('Ingresa las características de la orden (usa 0 o 1 para variables categóricas codificadas):')

input_data = {}
for col in encoder_columns:
    if col == target_column:
        continue
    input_data[col] = st.number_input(f'Valor para {col}', value=0.0)

if st.button('Predecir Estado y Probabilidades'):
    try:
        df_input = pd.DataFrame([input_data])
        num_cols = list(scaler.feature_names_in_)
        df_input[num_cols] = scaler.transform(df_input[num_cols])
        pred = model.predict(df_input)[0]
        st.success(f'Predicción del estado: **{pred}**')
        if hasattr(model, 'predict_proba'):
            probs = model.predict_proba(df_input)[0]
            df_probs = pd.DataFrame({'Estado': model.classes_, 'Probabilidad': probs}).sort_values('Probabilidad', ascending=False)
            st.subheader('Probabilidades por clase')
            st.bar_chart(df_probs.set_index('Estado'))
            st.dataframe(df_probs, use_container_width=True)
    except Exception as e:
        st.error(f'Error al predecir: {e}')
