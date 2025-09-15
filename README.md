# Análise e Visualização de Trades com Inteligência Artificial

![Python](https://img.shields.io/badge/Python-3.9%2B-blue.svg)
![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)

Este projeto apresenta uma solução em Python para analisar ativos do mercado financeiro, utilizando indicadores técnicos clássicos e um modelo de Machine Learning para identificar e visualizar potenciais oportunidades de compra e venda utilizando imagens gráficas.

## 🎯 O Problema de Negócio

A tomada de decisão no mercado de capitais é uma tarefa complexa que envolve a análise de um grande volume de dados em tempo real. Muitos investidores e traders dependem de análises técnicas manuais, o que pode ser demorado e suscetível a vieses emocionais. A automação dessa análise, enriquecida com previsões de um modelo de IA, pode otimizar a estratégia e a identificação de padrões de mercado.

## 💡 Solução Proposta

Este sistema automatiza o processo de análise de ponta a ponta:

1.  **Coleta de Dados:** Busca automaticamente dados históricos de um determinado ativo financeiro.
2.  **Engenharia de Atributos:** Calcula uma série de indicadores técnicos (como Médias Móveis, RSI, Bandas de Bollinger, etc.) que servirão de base para o modelo.
3.  **Modelagem Preditiva:** Treina um modelo de classificação (`[Ex: RandomForest, XGBoost, ou uma Rede Neural Simples]`) para prever sinais de **compra**, **venda** ou **manutenção** com base nos indicadores.
4.  **Visualização Estratégica:** Gera gráficos claros que exibem o preço do ativo, os indicadores técnicos e os pontos de entrada e saída recomendados pela IA, facilitando a interpretação dos resultados.

## 🛠️ Funcionalidades Principais

* **Coleta de Dados Históricos:** Conexão com APIs financeiras (ex: yfinance) para obter dados de cotações (OHLCV).
* **Cálculo de Indicadores:** Implementação flexível para adicionar diversos indicadores de análise técnica.
* **Treinamento e Previsão:** Rotina de treinamento do modelo de IA e aplicação para gerar sinais de trade.
* **Geração de Gráficos:** Visualizações ricas e informativas utilizando `[Ex: Matplotlib, Plotly ou Seaborn]`.

## 💻 Tecnologias Utilizadas

* **Linguagem:** Python 3
* **Análise de Dados:** Pandas, NumPy
* **Machine Learning:** Scikit-learn, `[TensorFlow/Keras/PyCaret, se aplicável]`
* **Visualização de Dados:** Matplotlib, Seaborn
* **Fonte de Dados:** yfinance

## 🚀 Como Utilizar

Siga os passos abaixo para executar o projeto em sua máquina local.

**1. Clone o repositório:**
```bash
git clone [https://github.com/VBGVictor/Grafics_Trades_IA.git](https://github.com/VBGVictor/Grafics_Trades_IA.git)
cd Grafics_Trades_IA
```

**2. Crie e ative um ambiente virtual**
```bash
python -m venv venv
# No Windows
venv\Scripts\activate
# No Linux/Mac
source venv/bin/activate
```

**3. Instale as dependências:**
```bash
pip install -r requirements.txt
```

**4. Execute  oscript principal:**
```bash
python main.py
```
