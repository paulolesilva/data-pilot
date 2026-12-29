import streamlit as st
import plotly.express as px
from metricas import (
    carregar_dados,
    calcular_receita_total,
    contar_pedidos,
    calcular_ticket_medio,
    contar_clientes_unicos,
    calcular_taxa_cancelamento,
    calcular_receita_media_por_cliente,
)
from chat_ia import perguntar_ao_agente

# Configuração inicial da página
st.set_page_config(page_title="Data Pilot - Vendas", page_icon="📊", layout="wide")

# Carrega os dados limpos
df = carregar_dados()

# Menu lateral com as duas opções exigidas pelo desafio
st.sidebar.title("🧭 Navegação")
menu = st.sidebar.radio("Escolha uma opção:", ["Painel de Vendas", "Chat com Dados"])

if menu == "Painel de Vendas":
    st.title("📊 Painel de Vendas - Data Pilot")

    # Filtro por categoria
    categorias = ["Todas"] + sorted(df["categoria"].unique().tolist())
    categoria_selecionada = st.selectbox("Filtrar por Categoria:", categorias)

    if categoria_selecionada != "Todas":
        df_filtrado = df[df["categoria"] == categoria_selecionada]
    else:
        df_filtrado = df

    # Cartões com as métricas principais (Linha 1)
    col1, col2, col3 = st.columns(3)
    col1.metric("💰 Receita Total", f"R$ {calcular_receita_total(df_filtrado):,.2f}")
    col2.metric("📦 Pedidos Concluídos", contar_pedidos(df_filtrado))
    col3.metric("🎫 Ticket Médio", f"R$ {calcular_ticket_medio(df_filtrado):,.2f}")

    # Cartões com as métricas complementares e a melhoria (Linha 2)
    col4, col5, col6 = st.columns(3)
    col4.metric("👥 Clientes Únicos", contar_clientes_unicos(df_filtrado))
    col5.metric("❌ Taxa de Cancelamento", f"{calcular_taxa_cancelamento(df_filtrado)}%")
    col6.metric("⭐ Receita Média / Cliente", f"R$ {calcular_receita_media_por_cliente(df_filtrado):,.2f}")

    st.divider()

    # Gráfico de Receita por Mês (apenas pedidos concluídos)
    st.subheader("📈 Receita Mensal (Pedidos Concluídos)")
    df_concluidos = df_filtrado[df_filtrado["status"] == "concluído"].copy()
    df_concluidos["mes"] = df_concluidos["data"].dt.to_period("M").astype(str)

    receita_mensal = (
        df_concluidos.groupby("mes", as_index=False)["receita"]
        .sum()
        .sort_values("mes")
    )

    fig = px.bar(
        receita_mensal,
        x="mes",
        y="receita",
        text_auto=".2s",
        labels={"mes": "Mês", "receita": "Receita (R$)"},
        title=f"Evolução da Receita - Categoria: {categoria_selecionada}",
    )
    st.plotly_chart(fig, width="stretch")

elif menu == "Chat com Dados":
    st.title("🤖 Chat com Dados - Data Pilot")
    st.write("Pergunte sobre receita total, pedidos concluídos, ticket médio, clientes únicos, taxa de cancelamento ou receita média por cliente.")

    # Inicializa o histórico da conversa na tela
    if "historico" not in st.session_state:
        st.session_state.historico = []

    # Mostra mensagens anteriores
    for msg in st.session_state.historico:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    # Caixa de texto para o usuário perguntar
    pergunta = st.chat_input("Ex: Qual foi a receita total e o ticket médio?")

    if pergunta:
        # Mostra a pergunta do usuário
        st.session_state.historico.append({"role": "user", "content": pergunta})
        with st.chat_message("user"):
            st.markdown(pergunta)

        # Chama o agente de IA e mostra a resposta
        with st.chat_message("assistant"):
            with st.spinner("Consultando ferramentas e calculando..."):
                resposta = perguntar_ao_agente(pergunta, df)
                st.markdown(resposta)
        st.session_state.historico.append({"role": "assistant", "content": resposta})

