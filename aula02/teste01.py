# Enunciado: "... o gerente precisa verificar os registros da planilha para 
# conferir os dados, descobrir quantas unidades foram vendidas no período, 
# calcular a média de preços dos produtos, identificar o maior valor e o menor
#  valor de faturamento, expor os produtos que receberam avaliações baixas dos
#  clientes e exibir apenas os produtos com faturamento acima da média"

import pandas as pd

df_vendas_roupas = pd.read_excel('./aula02/vendas_roupas.xlsx')

# print('\n\nTotal de unidades vendidas de todos os produtos')
# print(f'\nTotal (unidades): {df_vendas_roupas["Unidades Vendidas"].sum()}')

# print('\n\nMédia de preço dos produtos')
# print(f'\nValor médio (R$): {round(df_vendas_roupas["Preco por Unidade (R$)"].mean(), 2)}')

print('\n\nProduto(s) com maior valor de faturamento total')
print(df_vendas_roupas[df_vendas_roupas['Faturamento Total (R$)'] == df_vendas_roupas['Faturamento Total (R$)'].max()])

print('\n\nProduto(s) com menor valor de faturamento total')
print(df_vendas_roupas[df_vendas_roupas['Faturamento Total (R$)'] == df_vendas_roupas['Faturamento Total (R$)'].min()])

# print('\n\nMenor valor de faturamento')
# print(f'\nMenor Valor (R$): {df_vendas_roupas["Faturamento Total (R$)"].min()}')

# print('\n\nProdutos com nível de satisfação "baixo"')
# print(df_vendas_roupas[df_vendas_roupas['Satisfacao'] == 'BAIXO'])

# print('\n\nProdutos com faturamento total acima da média')
# print(f'\nValor médio (R$): {round(df_vendas_roupas["Faturamento Total (R$)"].mean(), 2)}')
# print(df_vendas_roupas[df_vendas_roupas['Faturamento Total (R$)'] > df_vendas_roupas['Faturamento Total (R$)'].mean()])