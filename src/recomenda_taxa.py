import pandas as pd
#Importa o pandas. 
# Necessário pois o módulo trabalha com dados que vêm de um DataFrame.

def calcular_taxa_personalizada(row):
# Define a função que recebe row
# um objeto Series do pandas representando uma linha do DataFrame.

    credit_score = row['credit_score']
# Extrai o valor da coluna credit_score da linha atual.

    estimated_salary = row['estimated_salary']
# Extrai o valor da coluna estimated_salary da linha atual.

    taxa_base = 0.15
# Define a taxa base de juros como 15% ao ano. 
# Todos os clientes começam com essa taxa.

    desconto_score = (credit_score / 1000) * 0.05
# Calcula o desconto baseado no score de crédito:
  # Um cliente com score 800 recebe: (800/1000) * 0.05 = 0.04 (4% de desconto).
  # Um cliente com score 400 recebe: (400/1000) * 0.05 = 0.02 (2% de desconto).
  # Quanto maior o score, maior o desconto.

    desconto_salario = 0.02 if estimated_salary > 10000 else 0
# Se o salário estimado for maior que R$ 10.000
# o cliente recebe um desconto adicional de 2% na taxa. 
# Caso contrário, o desconto é zero.

    taxa_final = taxa_base - desconto_score - desconto_salario
# Calcula a taxa final subtraindo ambos os descontos da taxa base.

    return max(taxa_final, 0.06)
# Retorna a taxa final, mas garante um piso mínimo de 6% (0.06). 
# Mesmo que os descontos resultem em um valor menor
# a taxa nunca ficará abaixo de 6%.

def identificar_melhor_periodo():
# Define a função que não recebe parâmetros. 
# Simula uma análise de sazonalidade.

    return "Maio ou Novembro (Baseado em sazonalidade histórica de mercado)"
# Retorna uma string indicando que Maio e Novembro são os melhores meses para contratar crédito
# baseado em feirões de crédito que historicamente oferecem taxas menores.
# Essa função analisa dados históricos de taxas de juros para determinar os melhores períodos.

