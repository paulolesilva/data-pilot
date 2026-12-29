# 📊 Data Pilot — Painel de Vendas e Agente de Dados com IA

O **Data Pilot** é uma aplicação interativa desenvolvida em Python que combina análise de dados tradicional com Inteligência Artificial Generativa. O sistema permite visualizar indicadores de vendas em um painel interativo e conversar com os dados em português natural, onde um agente de IA escolhe e executa funções Python para responder com precisão — **o Python faz os cálculos, e a IA apenas explica os resultados**.

---

## 📸 Demonstração do Projeto

### 1. Painel de Vendas Interativo
![Painel de Vendas](prints/painel.png)

### 2. Chat com Dados (Agente com Tool Calling)
![Chat com Dados](prints/chat.png)

---

## 🏗️ Arquitetura em Camadas

O projeto foi estruturado em camadas independentes:

* **`gerar_dados.py`**: Gera a base de dados bruta (`sales.csv`) simulando registros de vendas com inconsistências propositais (datas em texto, status não padronizados e registros duplicados).
* **`limpeza.py`**: Realiza o tratamento dos dados com Pandas (conversão de datas, padronização de status, remoção de duplicados e cálculo de receita) e exporta o arquivo limpo (`sales_clean.csv` com separador `;` e decimal `,`).
* **`metricas.py`**: Camada de regras de negócio contendo funções isoladas para cada indicador sobre pedidos concluídos.
* **`chat_ia.py`**: Integração com a API do **OpenRouter** (`openrouter/free`) utilizando *Function/Tool Calling* para que o modelo selecione a função adequada sem inventar números.
* **`app.py`**: Interface web construída com **Streamlit** e gráficos interativos em **Plotly**, dividida em dois menus (*Painel de Vendas* e *Chat com Dados*).

---

## 🛠️ Ferramentas Disponíveis para o Agente de IA

O modelo de linguagem tem acesso às seguintes funções analíticas:

1. `calcular_receita_total`: Soma o faturamento total dos pedidos concluídos.
2. `contar_pedidos`: Conta o número total de pedidos concluídos.
3. `calcular_ticket_medio`: Calcula o valor médio gasto por pedido concluído.
4. `contar_clientes_unicos`: Conta quantos clientes distintos realizaram pedidos concluídos.
5. `calcular_taxa_cancelamento`: Calcula o percentual de pedidos cancelados sobre o total.
6. `calcular_receita_media_por_cliente` *(Melhoria implementada)*: Calcula a receita média gerada por cada cliente único nos pedidos concluídos.

---

## 🚀 Como Instalar e Rodar Localmente

1. **Clone este repositório:**
   ```bash
   git clone https://github.com
   cd data-pilot
   ```

2. **Instale as dependências:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure as variáveis de ambiente:**
   * Crie uma conta gratuita no [OpenRouter](https://openrouter.ai) e gere sua chave de API.
   * Copie o arquivo `.env.example` para `.env`:
     ```bash
     cp .env.example .env
     ```
   * Cole sua chave no arquivo `.env`:
     ```env
     OPENROUTER_API_KEY=sua_chave_aqui
     MODEL_NAME=openrouter/free
     ```

4. **Execute a preparação dos dados (opcional, pois o `sales_clean.csv` já está incluído):**
   ```bash
   python gerar_dados.py
   python limpeza.py
   ```

5. **Inicie a aplicação Streamlit:**
   ```bash
   python -m streamlit run app.py
   ```
