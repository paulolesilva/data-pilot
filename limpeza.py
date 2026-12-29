import pandas as pd

# 1. Lê o arquivo bruto gerado anteriormente
df = pd.read_csv("sales.csv")

# 2. Converte a coluna 'data' para o formato de data real do Pandas
df["data"] = pd.to_datetime(df["data"])

# 3. Padroniza o 'status' (tira espaços extras, deixa tudo minúsculo e troca 'concluido' sem acento)
df["status"] = (
    df["status"]
    .str.strip()
    .str.lower()
    .str.replace("concluido", "concluído", regex=False)
)

# 4. Remove as linhas duplicadas (vai cair de 155 para 150 linhas)
df = df.drop_duplicates()

# 5. Cria a coluna 'receita' multiplicando quantidade pelo preço unitário
df["receita"] = df["quantidade"] * df["preco_unitario"]

# 6. Salva o arquivo limpo usando ';' como separador e ',' como decimal
df.to_csv("sales_clean.csv", sep=";", decimal=",", index=False)

print("Limpeza concluída! Total de linhas válidas:", len(df))
print("Status encontrados:", df["status"].unique())
