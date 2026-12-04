import os
import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import create_engine
from urllib.parse import quote_plus

# Carrega as variáveis do arquivo .env
load_dotenv()

# Conexão via SQLAlchemy
senha = quote_plus(os.getenv('DB_PASSWORD'))
url = (
    f"mssql+pyodbc://{os.getenv('DB_USER')}:{senha}@{os.getenv('DB_SERVER')}"
    f"/{os.getenv('DB_NAME')}?driver=ODBC+Driver+17+for+SQL+Server&TrustServerCertificate=yes"
)
engine = create_engine(url)

# Extract: puxa os dados com o nome do operador
query = """
SELECT C.id, O.nome AS operador, C.mes, C.ano, C.valor
FROM dbo.Comissoes C
INNER JOIN dbo.Operadores O ON O.id = C.operador_id
"""
df = pd.read_sql(query, engine)

# Transform 1: cria coluna de data
df['data'] = pd.to_datetime(dict(year=df['ano'], month=df['mes'], day=1))

# Transform 2: cria faixa de valor
df['faixa'] = pd.cut(df['valor'],
                     bins=[0, 1200, 1800, 9999],
                     labels=['Baixa', 'Media', 'Alta'])

# --- Inspeção (descomente se quiser conferir) ---
# print(df.head(10))
# print(df.dtypes)
# print(df.isnull().sum())
# print(df.describe())

# Load: salva o resultado em Excel
df.to_excel("comissoes_tratadas.xlsx", index=False)
print(f"Arquivo gerado com {len(df)} linhas: comissoes_tratadas.xlsx")