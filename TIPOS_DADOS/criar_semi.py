# Dados semi estruturados
# json

import pandas as pd
dados_json = { 
    "Nome": ["Tiago", "Henrique", "Ana", "Marcia", "Leila"],
    "Idade":[ 23,18,28,32,45],
    "Cidade": ["Sao Paulo", "Rio de Janeiro", "Rio Grande do Sul", "Brasilia", "Belo Horizonte"]

}

#converter em data frame
df_json = pd.DataFrame(dados_json)

df_json.to_json("dadosSemi.json", orient="records", lines=False)