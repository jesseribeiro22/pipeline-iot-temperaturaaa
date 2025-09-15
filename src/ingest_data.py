import pandas as pd
from sqlalchemy import create_engine
import os

# --- 1. Configurações ---
CSV_PATH = 'data/IOT-temp.csv'

# String de conexão com o PostgreSQL
# Formato: postgresql://usuario:senha@host:porta/database
# O usuário padrão do postgres é 'postgres'
# A senha é a que definimos no comando docker run ('admin')
# O host é 'localhost' pois o Docker expõe o contêiner para o Codespaces
# O nome do banco de dados padrão também é 'postgres'
DB_URL = 'postgresql://postgres:admin@localhost:5432/postgres'
TABLE_NAME = 'temperature_readings'

def ingest_data():
    """
    Lê dados de um CSV, trata-os e insere em uma tabela no PostgreSQL.
    """
    print("Iniciando o processo de ingestão de dados...")

    if not os.path.exists(CSV_PATH):
        print(f"Erro: O arquivo {CSV_PATH} não foi encontrado.")
        return

    try:
        # --- Leitura e Tratamento dos Dados ---
        print(f"Lendo o arquivo CSV de {CSV_PATH}...")
        df = pd.read_csv(CSV_PATH)
        
        print("Tratando os dados...")
        df.rename(columns={
            'room_id/id': 'room_id_from_sensor',
            'out/in': 'out_or_in'
        }, inplace=True)
        df['noted_date'] = pd.to_datetime(df['noted_date'], dayfirst=True)
        df['temp'] = pd.to_numeric(df['temp'], errors='coerce')
        df.dropna(subset=['temp'], inplace=True)
        df['temp'] = df['temp'].astype(int)
        print(f"Dados tratados. {len(df)} linhas válidas prontas para inserção.")

        # --- Conexão e Inserção no Banco de Dados ---
        print(f"Conectando ao banco de dados em {DB_URL.split('@')[1]}...")
        engine = create_engine(DB_URL)
        
        print(f"Inserindo {len(df)} linhas na tabela '{TABLE_NAME}'...")
        # O método to_sql do pandas faz tudo: cria a tabela e insere os dados.
        # if_exists='replace' apaga a tabela se ela já existir e a cria novamente.
        # Isso é ótimo para re-executar o script sem gerar erros ou duplicatas.
        df.to_sql(TABLE_NAME, engine, if_exists='replace', index=False)

        print("----------------------------------------------------")
        print(f"SUCESSO: Os dados foram inseridos na tabela '{TABLE_NAME}'.")
        print("----------------------------------------------------")

    except Exception as e:
        print(f"Ocorreu um erro durante o processo: {e}")

if __name__ == "__main__":
    ingest_data()



