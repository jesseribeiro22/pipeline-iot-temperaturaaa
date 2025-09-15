import streamlit as st
import pandas as pd
import plotly.express as px
from sqlalchemy import create_engine

# --- 1. Configurações e Conexão ---
st.set_page_config(layout="wide")
st.title('Dashboard de Temperaturas IoT')

# String de conexão com o PostgreSQL
DB_URL = 'postgresql://postgres:admin@localhost:5432/postgres'

@st.cache_data
def load_data(view_name):
    """
    Função para carregar dados de uma view específica do banco de dados.
    Usa cache para não recarregar os dados a cada interação.
    """
    try:
        engine = create_engine(DB_URL)
        df = pd.read_sql(f"SELECT * FROM {view_name}", engine)
        return df
    except Exception as e:
        st.error(f"Erro ao carregar dados da view {view_name}: {e}")
        return pd.DataFrame()

# --- 2. Carregamento dos Dados das Views ---
df_avg_temp = load_data('avg_temp_por_sala')
df_leituras_hora = load_data('leituras_por_hora')
df_temp_max_min = load_data('temp_max_min_por_dia')

# --- 3. Layout do Dashboard ---

# Gráfico 1: Média de temperatura por sala
st.header('Média de Temperatura por Sala')
if not df_avg_temp.empty:
    fig1 = px.bar(df_avg_temp, 
                  x='room_id_from_sensor', 
                  y='avg_temp',
                  labels={'room_id_from_sensor': 'Sala', 'avg_temp': 'Temperatura Média (°C)'},
                  title='Temperatura Média por Sala')
    st.plotly_chart(fig1, use_container_width=True)
else:
    st.warning("Não foi possível carregar os dados para o gráfico de temperatura média.")

# Gráfico 2: Contagem de leituras por hora
st.header('Leituras por Hora do Dia')
if not df_leituras_hora.empty:
    fig2 = px.bar(df_leituras_hora, 
                   x='hora', 
                   y='contagem',
                   labels={'hora': 'Hora do Dia', 'contagem': 'Número de Leituras'},
                   title='Distribuição de Leituras ao Longo do Dia')
    st.plotly_chart(fig2, use_container_width=True)
else:
    st.warning("Não foi possível carregar os dados para o gráfico de leituras por hora.")

# Gráfico 3: Temperaturas máximas e mínimas por dia
st.header('Temperaturas Máximas e Mínimas por Dia')
if not df_temp_max_min.empty:
    # Garante que a coluna 'dia' é do tipo data para o gráfico
    df_temp_max_min['dia'] = pd.to_datetime(df_temp_max_min['dia'])
    fig3 = px.line(df_temp_max_min, 
                   x='dia', 
                   y=['temp_max', 'temp_min'],
                   labels={'dia': 'Data', 'value': 'Temperatura (°C)'},
                   title='Variação da Temperatura Máxima e Mínima')
    st.plotly_chart(fig3, use_container_width=True)
else:
    st.warning("Não foi possível carregar os dados para o gráfico de temperaturas diárias.")



