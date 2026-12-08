# ETL de Comissões

Pipeline ETL em Python que extrai dados de comissões do SQL Server, trata e exporta para Excel.

## O que faz

- **Extract:** conecta no SQL Server (via SQLAlchemy) e puxa as comissões com o nome do operador
- **Transform:** cria coluna de data a partir de mês/ano e classifica os valores em faixas (Baixa/Média/Alta)
- **Load:** exporta o resultado tratado para um arquivo Excel

## Stack

- Python 3.12
- pandas
- SQLAlchemy + pyodbc
- openpyxl

## Boas práticas aplicadas

- Credenciais fora do código, em arquivo `.env`
- Ambiente virtual isolado (`venv`)
- Dependências documentadas em `requirements.txt`

## Como rodar

1. Criar e ativar um ambiente virtual
2. `pip install -r requirements.txt`
3. Criar um `.env` com as credenciais do banco
4. `python extrair.py`


## Análise

Além do ETL, o projeto gera um resumo por operador (total, média e quantidade de comissões) e um gráfico:

![Gráfico de comissões](grafico_comissoes.png)