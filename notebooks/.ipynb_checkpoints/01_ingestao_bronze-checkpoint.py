# Databricks notebook source
# MAGIC %md
# MAGIC # 01 - Ingestão Bronze
# MAGIC
# MAGIC Esta etapa lê os arquivos brutos enviados pelo banco e grava em tabelas Delta na camada Bronze.
# MAGIC A camada Bronze preserva os dados como chegaram, permitindo rastreabilidade e auditoria.

from pyspark.sql.functions import current_timestamp, input_file_name

raw_path = "/FileStore/banking_compliance/raw"
bronze_path = "/mnt/datalake/bronze/banking_compliance"

clientes = (
    spark.read.option("header", True).option("inferSchema", True)
    .csv(f"{raw_path}/clientes.csv")
    .withColumn("data_ingestao", current_timestamp())
    .withColumn("arquivo_origem", input_file_name())
)

contas = (
    spark.read.option("header", True).option("inferSchema", True)
    .csv(f"{raw_path}/contas.csv")
    .withColumn("data_ingestao", current_timestamp())
    .withColumn("arquivo_origem", input_file_name())
)

transacoes = (
    spark.read.option("header", True).option("inferSchema", True)
    .csv(f"{raw_path}/transacoes.csv")
    .withColumn("data_ingestao", current_timestamp())
    .withColumn("arquivo_origem", input_file_name())
)

regras = (
    spark.read.option("header", True).option("inferSchema", True)
    .csv(f"{raw_path}/regras_compliance.csv")
    .withColumn("data_ingestao", current_timestamp())
    .withColumn("arquivo_origem", input_file_name())
)

clientes.write.format("delta").mode("overwrite").save(f"{bronze_path}/clientes")
contas.write.format("delta").mode("overwrite").save(f"{bronze_path}/contas")
transacoes.write.format("delta").mode("overwrite").save(f"{bronze_path}/transacoes")
regras.write.format("delta").mode("overwrite").save(f"{bronze_path}/regras_compliance")

# MAGIC %md
# MAGIC ## Resultado esperado
# MAGIC Dados brutos carregados em Delta Lake, mantendo data de ingestão e arquivo de origem.
