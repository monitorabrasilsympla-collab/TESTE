import streamlit as st
import pandas as pd
import numpy as np
import joblib
import os

st.set_page_config(page_title="Passos Mágicos", page_icon="✨")

st.title("✨ Passos Mágicos")
st.subheader("Sistema de Alerta Precoce")

# Verificar ambiente
st.sidebar.info("Teste de deploy")

# Menu simples
opcao = st.sidebar.radio("Menu", ["Preditor", "Sobre"])

if opcao == "Preditor":
    st.header("Preditor de Risco")
    
    with st.form("form"):
        iaa = st.slider("IAA", 0.0, 10.0, 7.0)
        ieg = st.slider("IEG", 0.0, 10.0, 6.0)
        ips = st.slider("IPS", 0.0, 10.0, 6.0)
        ida = st.slider("IDA", 0.0, 10.0, 5.0)
        ian = st.slider("IAN", 0.0, 10.0, 7.0)
        
        if st.form_submit_button("Calcular"):
            # Fórmula simples
            risco = (
                (ian < 6) * 0.4 +
                (ieg < 5) * 0.3 +
                (ida < 5) * 0.2 +
                (ips < 5) * 0.1
            )
            risco = min(risco, 0.95)
            
            if risco >= 0.7:
                st.error(f"🚨 ALTO RISCO: {risco:.1%}")
            elif risco >= 0.3:
                st.warning(f"⚠️ RISCO MÉDIO: {risco:.1%}")
            else:
                st.success(f"✅ BAIXO RISCO: {risco:.1%}")

else:
    st.header("Sobre")
    st.write("Versão de teste para deploy")