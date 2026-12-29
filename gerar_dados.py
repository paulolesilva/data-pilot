import pandas as pd
import random
from datetime import datetime, timedelta

random.seed(42)

produtos = [
    ("Notebook Pro", "Eletrônicos", 4500.00),
    ("Mouse Sem Fio", "Acessórios", 120.00),
    ("Teclado Mecânico", "Acessórios", 350.00),
    ("Monitor 27 pol", "Eletrônicos", 1600.00),
    ("Cadeira Ergonômica", "Móveis", 1100.00),
    ("Mesa de Escritório", "Móveis", 850.00),
    ("Webcam HD", "Acessórios", 280.00),
    ("Headset Gamer", "Acessórios", 420.00),
]

clientes = [f"CLI_{i:03d}" for i in range(1, 41)]
# Status propositalmente bagunçados para testar a limpeza
status_opcoes = ["Concluído", "concluido", "CONCLUIDO ", "Cancelado", "cancelado", "Pendente"]

linhas = []
data_inicial = datetime(2025, 1, 1)

for i in range(1, 151):
    prod, cat, preco = random.choice(produtos)
    qtd = random.randint(1, 5)
    data = (data_inicial + timedelta(days=random.randint(0, 360))).strftime("%Y-%m-%d")
    status = random.choices(status_opcoes, weights=[30, 25, 20, 10, 5, 10])[0]
    cliente = random.choice(clientes)
    
    linhas.append({
        "id_pedido": f"PED_{i:04d}",
        "data": data,
        "cliente_id": cliente,
        "produto": prod,
        "categoria": cat,
        "quantidade": qtd,
        "preco_unitario": preco,
        "status": status
    })

# Adiciona 5 linhas duplicadas propositalmente para a limpeza remover
linhas.extend(linhas[:5])

df = pd.DataFrame(linhas)
df.to_csv("sales.csv", index=False)
print("Arquivo sales.csv criado com sucesso! Total de linhas:", len(df))
