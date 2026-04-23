import pandas as pd
# import os

#tornando se em variavel

df_excel = pd.read_excel("TIPOS_DADOS/dadosEstruturados.xlsx", sheet_name=["Planilha Estruturado"])

print(df_excel)