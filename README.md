# 🩺 Triagem de Risco para Progressão de Diabetes com Machine Learning

Projeto prático e independente de **Ciência de Dados aplicada à Saúde e Atenção Farmacêutica**, desenvolvido em **Python** para apoiar a estratificação de pacientes com maior risco de progressão do diabetes a partir de parâmetros clínicos e laboratoriais.

## 🎯 Objetivo
Construir um modelo de classificação binária (`Baixo Risco` vs. `Alto Risco`) para simular o apoio à triagem farmacêutica inicial, identificando quais biomarcadores clínicos mais influenciam o agravamento do quadro do paciente.

## 📊 Metodologia e Resultados
* **Base de dados:** Conjunto clínico oficial do `Scikit-Learn` (*Diabetes Dataset*, contendo variáveis como IMC, pressão arterial e perfil lipídico/glicêmico).
* **Algoritmo:** `Random Forest Classifier` (divisão de 80% para treino e 20% para teste).
* **Desempenho:** **~72% de acurácia** na triagem de pacientes inéditos.
* **Insights clínicos:** O **IMC (`bmi`)**, os **triglicerídeos séricos (`s5`)** e a **pressão arterial (`bp`)** foram os fatores de maior peso na decisão do modelo, reforçando a relação direta com a síndrome metabólica e a resistência à insulina.

## 🛠️ Tecnologias Utilizadas
* **Python** | **Pandas** | **Scikit-Learn** | **Matplotlib** | **Google Colab**
