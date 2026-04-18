Credit Optimizer: Inteligência de Dados para E-commerce

Este projeto foi desenvolvido para resolver um problema comum no e-commerce: o abandono de carrinhos em produtos de alto valor devido às taxas de juros elevadas. A solução utiliza Python para processar perfis bancários e Power BI para visualização estratégica, criando um simulador de taxas personalizadas.

- Objetivo do Projeto

O objetivo principal é calcular taxas de juros sob medida para cada cliente com base no seu score de crédito e renda estimada, premiando bons pagadores com condições melhores e aumentando a conversão de vendas.

- Tecnologias Utilizadas

Linguagem: Python 

Bibliotecas: Pandas, Matplotlib, Seaborn

Visualização: Power BI Desktop

Organização: Modularização de código com scripts na pasta src

Estrutura do Repositório

data/: Contém o dataset original (Bank Customer Churn Prediction.csv).

src/: Scripts Python com a lógica de negócio (recomenda_taxa.py).

eda_credito.ipynb: Jupyter Notebook com a análise exploratória e processamento dos dados.

dados_credito_otimizados.csv: Arquivo gerado pelo Python com as taxas calculadas para consumo no BI.

Simulador_de_crédito_para_E-commerce.pbix: Arquivo do dashboard interativo.

Insights e Regras de Negócio
Lógica de Taxas: Implementei um algoritmo que reduz a taxa base de juros (15%) conforme o aumento do score de crédito e faixa salarial.

Correlação de Risco: O dashboard comprova visualmente que clientes com score acima de 700 recebem as melhores ofertas.

Sazonalidade: Identifiquei através de análise de mercado que os meses de maio e novembro são os períodos ideais para contratação devido a feirões de crédito.

 Dashboard Final
O dashboard conta com cartões de KPI (Taxa Média, Público Alvo e Renda), gráfico de dispersão para validação da regra de negócio e simulador por ID de cliente.
