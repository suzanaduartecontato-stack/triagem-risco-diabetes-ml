import streamlit as st
import pandas as pd
from sklearn.ensemble import RandomForestClassifier

st.set_page_config(page_title="Triagem Clínica - Diabetes", layout="wide")

st.title("Triagem de Risco para Diabetes (Parâmetros Reais)")
st.markdown("Ferramenta de apoio à decisão farmacêutica utilizando valores laboratoriais e clínicos reais.")

df = pd.read_csv("diabetes_real.csv")
for col in ['plas', 'pres', 'mass']:
    df[col] = df[col].replace(0, df[col].median())

X = df[['plas', 'mass', 'age', 'pres']]
y = (df['class'] == 'tested_positive').astype(int)

modelo = RandomForestClassifier(random_state=42)
modelo.fit(X, y)

st.sidebar.header("Dados Clínicos do Paciente")
glicose = st.sidebar.number_input("Glicemia de Jejum (mg/dL)", min_value=50, max_value=300, value=110)
imc = st.sidebar.number_input("IMC (kg/m²)", min_value=15.0, max_value=60.0, value=25.0, step=0.5)
idade = st.sidebar.number_input("Idade (anos)", min_value=18, max_value=100, value=35)
pressao = st.sidebar.number_input("Pressão Arterial Diastólica (mmHg)", min_value=40, max_value=140, value=75)

if st.sidebar.button("Avaliar Risco Clínico", use_container_width=True):
    entrada = pd.DataFrame([[glicose, imc, idade, pressao]], columns=['plas', 'mass', 'age', 'pres'])
    risco = modelo.predict(entrada)[0]
    probabilidade = modelo.predict_proba(entrada)[0][1] * 100

    st.divider()
    st.subheader("Resultado da Triagem")
    
    col1, col2 = st.columns([1, 2])
    
    with col1:
        st.metric(label="Probabilidade (ML)", value=f"{probabilidade:.1f}%")
        st.progress(int(probabilidade))
        
    with col2:
        if risco == 1:
            st.error("**Alto Risco Identificado:** Recomenda-se encaminhamento médico e acompanhamento farmacoterapêutico prioritário.")
        elif imc >= 30.0 or glicose >= 100:
            st.warning("**Atenção Metabólica:** Embora a probabilidade estatística isolada seja baixa, valores de IMC ≥ 30 kg/m² ou glicemia ≥ 100 mg/dL indicam risco metabólico. Recomenda-se acompanhamento preventivo e avaliação de HbA1c.")
        else:
            st.success("**Baixo Risco Identificado:** Parâmetros dentro da faixa esperada. Manter acompanhamento preventivo de rotina.")

    with st.expander("Ver critérios clínicos utilizados na triagem"):
        st.write("- **Glicemia de Jejum:** Valores ≥ 100 mg/dL sinalizam atenção metabólica (faixa de pré-diabetes).")
        st.write("- **IMC:** Valores ≥ 30,0 kg/m² indicam obesidade e maior resistência insulínica associada.")
        st.write("- **Modelo Híbrido:** Combina a probabilidade do algoritmo *Random Forest* com diretrizes clínicas de rastreamento.")

st.caption("⚠️ Aviso: Ferramenta acadêmica híbrida (Machine Learning + critérios clínicos de triagem). Não substitui diagnóstico médico.")