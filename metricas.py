import pandas as pd

def carregar_dados() -> pd.DataFrame:
    """Lê o arquivo limpo respeitando o separador ';' e o decimal ','."""
    df = pd.read_csv("sales_clean.csv", sep=";", decimal=",")
    df["data"] = pd.to_datetime(df["data"])
    return df

def calcular_receita_total(df: pd.DataFrame) -> float:
    """Calcula a soma da receita apenas dos pedidos concluídos."""
    concluidos = df[df["status"] == "concluído"]
    return round(float(concluidos["receita"].sum()), 2)

def contar_pedidos(df: pd.DataFrame) -> int:
    """Conta o total de pedidos com status concluído."""
    concluidos = df[df["status"] == "concluído"]
    return int(len(concluidos))

def calcular_ticket_medio(df: pd.DataFrame) -> float:
    """Calcula o valor médio gasto por pedido concluído."""
    total_pedidos = contar_pedidos(df)
    if total_pedidos == 0:
        return 0.0
    receita = calcular_receita_total(df)
    return round(receita / total_pedidos, 2)

def contar_clientes_unicos(df: pd.DataFrame) -> int:
    """Conta quantos clientes distintos fizeram pedidos concluídos."""
    concluidos = df[df["status"] == "concluído"]
    return int(concluidos["cliente_id"].nunique())

def calcular_taxa_cancelamento(df: pd.DataFrame) -> float:
    """Calcula o percentual de pedidos cancelados sobre o total de pedidos."""
    if len(df) == 0:
        return 0.0
    cancelados = len(df[df["status"] == "cancelado"])
    return round((cancelados / len(df)) * 100, 2)

# --- MELHORIA EXTRA DO DESAFIO ---
def calcular_receita_media_por_cliente(df: pd.DataFrame) -> float:
    """Calcula quanto cada cliente único gerou de receita em média (pedidos concluídos)."""
    clientes = contar_clientes_unicos(df)
    if clientes == 0:
        return 0.0
    receita = calcular_receita_total(df)
    return round(receita / clientes, 2)

# Bloco de teste: só roda quando executamos 'python metricas.py' diretamente
if __name__ == "__main__":
    dados = carregar_dados()
    print("Receita Total: R$", calcular_receita_total(dados))
    print("Pedidos Concluídos:", contar_pedidos(dados))
    print("Ticket Médio: R$", calcular_ticket_medio(dados))
    print("Clientes Únicos:", contar_clientes_unicos(dados))
    print("Taxa de Cancelamento:", calcular_taxa_cancelamento(dados), "%")
    print("Receita Média por Cliente (Melhoria): R$", calcular_receita_media_por_cliente(dados))
