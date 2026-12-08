import os
import pandas as pd
import matplotlib.pyplot as plt
from dotenv import load_dotenv
from sqlalchemy import create_engine
from urllib.parse import quote_plus

load_dotenv()

# Conexão
senha = quote_plus(os.getenv('DB_PASSWORD'))
url = (
    f"mssql+pyodbc://{os.getenv('DB_USER')}:{senha}@{os.getenv('DB_SERVER')}"
    f"/{os.getenv('DB_NAME')}?driver=ODBC+Driver+17+for+SQL+Server&TrustServerCertificate=yes"
)
engine = create_engine(url)

# Extract
query = """
SELECT O.nome AS operador, C.valor
FROM dbo.Comissoes C
INNER JOIN dbo.Operadores O ON O.id = C.operador_id
"""
df = pd.read_sql(query, engine)

# Analise: total e media por operador
resumo = df.groupby('operador')['valor'].agg(['sum', 'mean', 'count'])
resumo.columns = ['total', 'media', 'qtd']
resumo = resumo.sort_values('total', ascending=False)

print(resumo)

# Grafico de barras: total por operador
resumo['total'].plot(kind='bar', color='#c04a1a')
plt.title('Total de Comissao por Operador')
plt.ylabel('Total (R$)')
plt.xlabel('Operador')
plt.tight_layout()
plt.savefig('grafico_comissoes.png', dpi=120)
print("\nGrafico salvo: grafico_comissoes.png")