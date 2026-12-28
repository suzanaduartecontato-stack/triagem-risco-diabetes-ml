# 🩺 Triagem de Risco para Progressão de Diabetes com Machine Learning

Projeto prático e independente de **Ciência de Dados aplicada à Saúde e Atenção Farmacêutica**, desenvolvido em **Python** para apoiar a estratificação de pacientes com maior risco de progressão do diabetes a partir de parâmetros clínicos e laboratoriais básicos.

## 🎯 Objetivo e Aplicação Clínica
Construir um modelo de classificação binária (`Baixo Risco` vs. `Alto Risco`) para atuar como **ferramenta de apoio à triagem farmacêutica inicial** (em farmácia comunitária, ambulatório ou revisão da farmacoterapia), identificando quais biomarcadores clínicos mais influenciam o agravamento do quadro ao longo de 1 ano.

## 📊 Metodologia e Resultados
* **Base de dados:** Conjunto clínico oficial do `Scikit-Learn` (*Diabetes Dataset*, com 442 registros contendo variáveis como idade, sexo, IMC, pressão arterial e perfil lipídico/glicêmico).
* **Modelagem e Baseline:** Divisão estratificada de 80% para treino e 20% para teste (`random_state=42`), comparando um modelo linear simples (**Regressão Logística** — **~74,2%** de acurácia) com o **Random Forest Classifier** (**~71,9%** de acurácia).
* **Auditoria Clínica (Matriz de Confusão — Random Forest):** Nos 89 pacientes de teste (`[[37, 12], [13, 27]]`), o modelo atingiu **68% de sensibilidade (*recall*)** para o grupo de Alto Risco (27 acertos reais e 13 falsos negativos), evidenciando a importância de ajustar o limiar de decisão em cenários de triagem para minimizar casos não detectados.
* **Insights Clínicos:** O **IMC (`bmi`)**, os **triglicerídeos séricos (`s5`)** e a **pressão arterial (`bp`)** foram os indicadores de maior peso na decisão, reforçando a relação clínica direta com a síndrome metabólica e a resistência à insulina.

## ⚠️ Limitações e Validação
* **Critério do alvo binário:** A divisão entre *Baixo Risco* (`0`) e *Alto Risco* (`1`) foi definida de forma exploratória pela mediana da progressão quantitativa da doença na amostra (`target`), não substituindo critérios diagnósticos oficiais (como HbA1c ou glicemia de jejum).
* **Tamanho da amostra:** O conjunto contém 442 registros clínicos padronizados, exigindo validação externa em populações maiores e mais diversas antes de qualquer aplicação assistencial.
* **Uso estritamente acadêmico:** Este projeto possui finalidade educacional e de portfólio, atuando apenas como apoio conceitual à triagem e não devendo ser utilizado para diagnóstico médico ou conduta terapêutica.

## 🛠️ Tecnologias Utilizadas
* **Python** | **Pandas** | **Scikit-Learn** | **Matplotlib** | **Google Colab**
