Pipeline de Dados com IoT e Docker
1. Visão Geral do Projeto
Este projeto foi desenvolvido para a disciplina de Arquiteturas Disruptivas: IoT, Big Data e IA. O objetivo é construir um pipeline de dados completo para processar, armazenar e visualizar leituras de temperatura de dispositivos IoT.
O pipeline realiza as seguintes etapas:
Ingestão: Um script Python lê os dados brutos de um arquivo CSV.
Tratamento: Os dados são limpos e transformados usando a biblioteca Pandas (nomes de colunas corrigidos, formatos de data ajustados).
Armazenamento: Os dados tratados são inseridos em um banco de dados PostgreSQL, que roda dentro de um contêiner Docker.
Análise: Views SQL são criadas no PostgreSQL para pré-calcular análises importantes (médias, contagens, etc.).
Visualização: Um dashboard interativo, construído com Streamlit e Plotly, conecta-se ao banco de dados e exibe os dados analisados em gráficos.
2. Tecnologias Utilizadas
Linguagem de Programação: Python 3
Banco de Dados: PostgreSQL (executando em um contêiner Docker)
Bibliotecas Python:
pandas: Para manipulação e tratamento dos dados.
psycopg2-binary e sqlalchemy: Para conectar o Python ao PostgreSQL.
streamlit: Para a criação do dashboard web interativo.
plotly: Para a geração dos gráficos.
Ambiente de Desenvolvimento: GitHub Codespaces
3. Como Executar o Projeto
Siga os passos abaixo para configurar e executar o pipeline de dados.
Pré-requisitos:
Docker instalado.
Python 3 instalado.
Passos:
Clone o repositório:
Bash
git clone <URL_DO_SEU_REPOSITORIO_AQUI>
cd <NOME_DO_SEU_REPOSITORIO>
Inicie o contêiner do PostgreSQL:
Este comando irá baixar a imagem do PostgreSQL e iniciar um contêiner chamado postgres-iot.
Bash
docker run --name postgres-iot -e POSTGRES_PASSWORD=admin -p 5432:5432 -d postgres
Instale as dependências Python:
Bash
pip install pandas psycopg2-binary sqlalchemy streamlit plotly
Execute o script de ingestão de dados:
Este script irá ler o arquivo CSV, tratar os dados e inseri-los no banco de dados PostgreSQL.
Bash
python3 src/ingest_data.py
Execute o dashboard Streamlit:
Após a ingestão, este comando iniciará o servidor web do dashboard.
Bash
streamlit run src/dashboard.py
Acesse o dashboard através do link fornecido no terminal.
4. Estrutura do Banco de Dados (Views SQL)
Para otimizar as consultas do dashboard, foram criadas três views no PostgreSQL:
1. avg_temp_por_sala
Propósito: Calcula a temperatura média para cada sala/sensor.
Código SQL:
SQL
CREATE VIEW avg_temp_por_sala AS
SELECT 
    room_id_from_sensor, 
    AVG(temp) as avg_temp
FROM 
    temperature_readings
GROUP BY 
    room_id_from_sensor;
2. leituras_por_hora
Propósito: Conta quantas leituras de temperatura foram registradas em cada hora do dia, permitindo identificar picos de atividade.
Código SQL:
SQL
CREATE VIEW leituras_por_hora AS
SELECT 
    EXTRACT(HOUR FROM noted_date) as hora, 
    COUNT(*) as contagem
FROM 
    temperature_readings
GROUP BY 
    hora
ORDER BY
    hora;
3. temp_max_min_por_dia
Propósito: Encontra a temperatura máxima e mínima registrada para cada dia.
Código SQL:
SQL
CREATE VIEW temp_max_min_por_dia AS
SELECT 
    DATE(noted_date) as dia, 
    MAX(temp) as temp_max, 
    MIN(temp) as temp_min
FROM 
    temperature_readings
GROUP BY 
    dia
ORDER BY
    dia;
5. Visualizações e Insights
O dashboard apresenta os dados analisados em três gráficos principais:
Média de Temperatura por Sala
![Gráfico de Média de Temperatura](docs/grafico1.png)


Insight: Como o conjunto de dados fornecido possui apenas um identificador de sala ("Room Admin"), o gráfico mostra uma única barra com a temperatura média geral de todas as leituras, que fica em torno de 31-32°C.
Leituras por Hora do Dia


![Gráfico de Leituras por Hora](docs/grafico2.png)


Insight: A distribuição de leituras não é uniforme. Há um pico notável de medições por volta das 14h (2 PM), indicando que o sistema pode estar configurado para registrar mais dados nesse período ou que mais eventos de temperatura ocorrem à tarde.
Temperaturas Máximas e Mínimas por Dia


![Gráfico de Temperaturas Diárias](docs/grafico3.png)


Insight: O gráfico de linhas mostra a variação da temperatura ao longo do tempo. É possível observar um aumento geral tanto das temperaturas máximas quanto das mínimas a partir de meados de setembro, sugerindo uma mudança sazonal ou uma alteração no ambiente monitorado. A grande variação na linha de temperatura mínima pode indicar eventos específicos, como a abertura de portas/janelas ou o acionamento de ar condicionado.