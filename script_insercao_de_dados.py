import pandas as pd
import psycopg2
from sqlalchemy import create_engine
import os

df = pd.read_csv("Telco_Cusomer_Churn.csv")
df["TotalCharges"] = pd.to_numeric(df["TotalCharges"], errors="coerce").fillna(0)
df.columns = df.columns.str.lower()

engine = create_engine("postgresql://frotapm:123456@localhost:5433/Telecom")

# 3. INSERIR CLIENTES
# ==============================
df_cliente = df[[
    "customerid", "gender", "seniorcitizen",
    "partner", "dependents"
]]

df_cliente.to_sql("cliente", engine, if_exists="append", index=False)

print("✔ Clientes inseridos.")

# Obter ids gerados
db_clientes = pd.read_sql("SELECT id_cliente, customerid FROM cliente", engine)

# ==============================
# 4. CRIAR CONTRATOS
# ==============================
df_merge = df.merge(db_clientes, on="customerid")

df_contrato = df_merge[[
    "id_cliente", "tenure", "contract",
    "paperlessbilling", "paymentmethod"
]]

df_contrato.to_sql("contrato", engine, if_exists="append", index=False)

print("✔ Contratos inseridos.")

db_contrato = pd.read_sql("SELECT id_contrato, id_cliente FROM contrato", engine)

df_merge2 = df_merge.merge(db_contrato, on="id_cliente")

# ==============================
# 5. SERVIÇOS INTERNET
# ==============================
df_internet = df_merge2[[
    "id_contrato", "internetservice", "onlinesecurity",
    "onlinebackup", "deviceprotection", "techsupport",
    "streamingtv", "streamingmovies"
]]

df_internet.to_sql("servicos_internet", engine, if_exists="append", index=False)

print("✔ Serviços de Internet inseridos.")

# ==============================
# 6. SERVIÇOS TELEFONIA
# ==============================
df_phone = df_merge2[[
    "id_contrato", "phoneservice", "multiplelines"
]]

df_phone.to_sql("servicos_telefonia", engine, if_exists="append", index=False)

print("✔ Serviços de Telefonia inseridos.")

# ==============================
# 7. FATURAMENTO
# ==============================
df_faturamento = df_merge2[[
    "id_contrato", "monthlycharges", "totalcharges"
]]

df_faturamento.to_sql("faturamento", engine, if_exists="append", index=False)

print("✔ Faturamento inserido.")

# ==============================
# 8. STATUS DO CONTRATO (Ativo/Cancelado)
# ==============================
df_merge2["status"] = df_merge2["churn"]


df_status = df_merge2[["id_contrato", "status"]]

df_status.to_sql("status_contrato", engine, if_exists="append", index=False)

print("✔ Status dos contratos inserido.")

print("\n🎉 TODOS OS DADOS FORAM DISTRIBUÍDOS NO DER!")