import pandas as pd
import numpy as np

df_planilha_custo = pd.read_csv('./aula02/planilha_de_custos.csv')

# print(df_planilha_custo.head(10))

# preparando os dados

df_planilha_custo['Custo Total (R$)'] = (
    df_planilha_custo['Preco de Compra (R$)'] + 
    (df_planilha_custo['Preco de Compra (R$)'] * df_planilha_custo['Imposto (%)'] / 100) +
    df_planilha_custo['Frete (R$)'] +
    df_planilha_custo['Taxa Operacional (R$)']
)

print('\n\nExibindo os custos dos produtos')
print(df_planilha_custo[['Produto', 'Custo Total (R$)']])

# Utilizando Numpy
# Array Numpy - ganho de performance

array_custos_totais = np.array(df_planilha_custo['Custo Total (R$)'])

media = np.mean(array_custos_totais)
mediana = np.median(array_custos_totais)

print(f'\n\nMédia dos custos: R$ {media:.2f}')
print(f'Mediana dos custos: R$ {mediana:.2f}')

# Obtenção dos quartis (medidas de posição)

q1 = np.quantile(array_custos_totais, 0.25)
q2 = np.quantile(array_custos_totais, 0.50)
q3 = np.quantile(array_custos_totais, 0.75)

print(f'\nQuartis')
print(f'Q1 (25%): R$ {q1:.2f}')
print(f'Q2 (50%): R$ {q2:.2f}')
print(f'Q3 (75%): R$ {q3:.2f}')

print('\n\nProdutos com o maior custo')
print(df_planilha_custo[df_planilha_custo['Custo Total (R$)'] > q3])

print('\n\nProdutos com o menor custo')
print(df_planilha_custo[df_planilha_custo['Custo Total (R$)'] < q1])