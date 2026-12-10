import pandas as pd
import numpy as np

df_materiais_construcao = pd.read_csv('./aula02/materiais_construcao.csv', sep=';')

print(df_materiais_construcao.head(10))

# print(df_materiais_construcao[['produto','categoria','fornecedor']])

# print(df_materiais_construcao.groupby('categoria').mean())