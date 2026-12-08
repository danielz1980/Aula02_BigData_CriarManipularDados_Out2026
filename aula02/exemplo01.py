import pandas as pd

df_vendas = pd.read_excel('./aula02/vendas_eletronicos.xlsx')

# print(df_vendas.head(10))  # imprime as 10 primeiras linhas do DataFrame

# print(df_vendas[['Produto','Faturamento Total (R$)']])  # imprime mais de uma série

print('\n\nTotal de faturamento de todos os produtos')
print(f'\nTotal (R$): {df_vendas["Faturamento Total (R$)"].sum()}')

print('\nMaior faturamento total:')
print(f'\n Valor (R$): {df_vendas["Faturamento Total (R$)"].max()}')

print('\nMenor faturamento total:')
print(f'\n Valor (R$): {df_vendas["Faturamento Total (R$)"].min()}')

print('\nMédia do faturamento total:')
print(f'\n Valor (R$): {round(df_vendas["Faturamento Total (R$)"].mean(), 2)}')

print('\nProdutos com faturamento total acima da média:')
print(f'\n Valor médio (R$): {round(df_vendas["Faturamento Total (R$)"].mean(), 2)}')
print(df_vendas[df_vendas['Faturamento Total (R$)'] > df_vendas['Faturamento Total (R$)'].mean()])

print('\nProdutos com nível de satisfação "alto"')
print(df_vendas[df_vendas['Satisfacao'] == 'ALTO'])
