import os
import json
from openai import OpenAI
from dotenv import load_dotenv
from metricas import (
    calcular_receita_total,
    contar_pedidos,
    calcular_ticket_medio,
    contar_clientes_unicos,
    calcular_taxa_cancelamento,
    calcular_receita_media_por_cliente,
)

# Carrega as variáveis do arquivo .env
load_dotenv()

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY"),
)

MODELO = os.getenv("MODEL_NAME", "openrouter/free")

# 1. Catálogo de ferramentas: é isso que a IA "lê" para decidir qual função chamar
FERRAMENTAS = [
    {
        "type": "function",
        "function": {
            "name": "calcular_receita_total",
            "description": "Calcula a receita total (faturamento) em reais apenas dos pedidos concluídos.",
            "parameters": {"type": "object", "properties": {}, "required": []},
        },
    },
    {
        "type": "function",
        "function": {
            "name": "contar_pedidos",
            "description": "Conta a quantidade total de pedidos concluídos.",
            "parameters": {"type": "object", "properties": {}, "required": []},
        },
    },
    {
        "type": "function",
        "function": {
            "name": "calcular_ticket_medio",
            "description": "Calcula o ticket médio (valor médio gasto por pedido concluído).",
            "parameters": {"type": "object", "properties": {}, "required": []},
        },
    },
    {
        "type": "function",
        "function": {
            "name": "contar_clientes_unicos",
            "description": "Conta quantos clientes únicos/distintos realizaram pedidos concluídos.",
            "parameters": {"type": "object", "properties": {}, "required": []},
        },
    },
    {
        "type": "function",
        "function": {
            "name": "calcular_taxa_cancelamento",
            "description": "Calcula o percentual (%) de pedidos cancelados sobre o total de pedidos.",
            "parameters": {"type": "object", "properties": {}, "required": []},
        },
    },
    {
        "type": "function",
        "function": {
            "name": "calcular_receita_media_por_cliente",
            "description": "Calcula a receita média gerada por cada cliente único nos pedidos concluídos.",
            "parameters": {"type": "object", "properties": {}, "required": []},
        },
    },
]

def perguntar_ao_agente(pergunta: str, df) -> str:
    """Envia a pergunta para o OpenRouter, executa a função pedida e retorna a resposta final."""
    
    # Mapeia o nome da ferramenta para a função Python real
    mapa_funcoes = {
        "calcular_receita_total": calcular_receita_total,
        "contar_pedidos": contar_pedidos,
        "calcular_ticket_medio": calcular_ticket_medio,
        "contar_clientes_unicos": contar_clientes_unicos,
        "calcular_taxa_cancelamento": calcular_taxa_cancelamento,
        "calcular_receita_media_por_cliente": calcular_receita_media_por_cliente,
    }

    mensagens = [
        {
            "role": "system",
            "content": (
                "Você é o Data Pilot, um assistente de análise de vendas. "
                "Responda sempre em português de forma clara e objetiva. "
                "Use as ferramentas disponíveis para obter os números exatos; nunca invente valores."
            ),
        },
        {"role": "user", "content": pergunta},
    ]

    try:
        # Primeira chamada: o modelo escolhe qual ferramenta usar
        resposta = client.chat.completions.create(
            model=MODELO,
            messages=mensagens,
            tools=FERRAMENTAS,
            tool_choice="auto",
        )

        mensagem_ia = resposta.choices[0].message

        # Verifica se o modelo pediu para executar alguma função
        if mensagem_ia.tool_calls:
            mensagens.append(mensagem_ia)

            for chamada in mensagem_ia.tool_calls:
                nome_funcao = chamada.function.name
                funcao_python = mapa_funcoes.get(nome_funcao)

                if funcao_python:
                    resultado_calculo = funcao_python(df)
                else:
                    resultado_calculo = "Função não encontrada."

                # Devolve o resultado exato do Python para a IA
                mensagens.append(
                    {
                        "role": "tool",
                        "tool_call_id": chamada.id,
                        "content": json.dumps({"resultado": resultado_calculo}, ensure_ascii=False),
                    }
                )

            # Segunda chamada: o modelo lê o resultado do Python e escreve a resposta final
            resposta_final = client.chat.completions.create(
                model=MODELO,
                messages=mensagens,
            )
            return resposta_final.choices[0].message.content

        # Caso o usuário dê apenas um "oi" e não precise de cálculo
        return mensagem_ia.content

    except Exception as erro:
        return f"⚠️ O modelo gratuito do OpenRouter oscilou ou atingiu o limite momentâneo. Tente enviar novamente em alguns segundos. (Detalhe: {erro})"
