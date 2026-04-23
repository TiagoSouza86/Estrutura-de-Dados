# DADOS ESTRUTURADOS 
# CRIACAO DE ARQUIVOS ESTRUTURADOS

# pip install pandad
# pip install openpyxl 

import pandas as pd

# Estrutura de Dicionario
dados_planilha = { 
    "Nome": ["Tiago", "Henrique", "Ana", "Marcia", "Leila"],
    "Idade":[ 23,18,28,32,45],
    "Cidade": ["Sao Paulo", "Rio de Janeiro", "Rio Grande do Sul", "Brasilia", "Belo Horizonte"]

}

df_planilha = pd.DataFrame(dados_planilha)

print(df_planilha)

#SALVAR NO EXCEL
with pd.ExcelWriter("DadosEstruturados.xlsx") as writer:
    df_planilha.to_excel(writer, sheet_name="Planilha Estruturado", index=False)