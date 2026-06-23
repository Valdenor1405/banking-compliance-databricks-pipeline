# Databricks notebook source
# MAGIC %md
# MAGIC # 02 - Transformação Silver
# MAGIC
# MAGIC A camada Silver aplica limpeza, padronização, tipagem, joins e validações.
# MAGIC Aqui os dados começam a ficar prontos para uso analítico.

from pyspark.sql.functions import col, to_date, regexp_replace, when, concat_ws, to_timestamp

bronze_path = "/mnt/datalake/bronze/banking_compliance"
silver_path = "/mnt/datalake/silver/banking_compliance"

clientes = spark.read.format("delta").load(f"{bronze_path}/clientes")
contas = spark.read.format("delta").load(f"{bronze_path}/contas")
transacoes = spark.read.format("delta").load(f"{bronze_path}/transacoes")

clientes_silver = (
    clientes
    .withColumn("cpf", regexp_replace(col("cpf").cast("string"), "[^0-9]", ""))
    .withColumn("data_cadastro", to_date(col("data_cadastro")))
    .withColumn("perfil_risco", col("perfil_risco").cast("string"))
    .withColumn("status_cliente", col("status_cliente").cast("string"))
)

contas_silver = (
    contas
    .withColumn("data_abertura", to_date(col("data_abertura")))
    .withColumn("status_conta", col("status_conta").cast("string"))
)

transacoes_silver = (
    transacoes
    .withColumn("data_transacao", to_date(col("data_transacao")))
    .withColumn("valor", col("valor").cast("double"))
    .withColumn("timestamp_transacao", to_timestamp(concat_ws(" ", col("data_transacao"), col("hora_transacao"))))
)

transacoes_enriquecidas = (
    transacoes_silver
    .join(contas_silver, "conta_id", "left")
    .join(clientes_silver, "cliente_id", "left")
)

transacoes_enriquecidas.write.format("delta").mode("overwrite").save(f"{silver_path}/transacoes_enriquecidas")

# MAGIC %md
# MAGIC ## Resultado esperado
# MAGIC Uma tabela Silver enriquecida com dados de transações, contas e clientes.
