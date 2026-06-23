# Databricks notebook source
# MAGIC %md
# MAGIC # 04 - Relatório de Auditoria
# MAGIC
# MAGIC Este notebook gera visões para recrutadores, auditores e áreas de negócio.
# MAGIC Mostra quantidade de alertas, níveis de risco e principais motivos.

from pyspark.sql.functions import count, sum as spark_sum

gold_path = "/mnt/datalake/gold/banking_compliance"

alertas = spark.read.format("delta").load(f"{gold_path}/alertas_compliance")

display(alertas)

display(
    alertas.groupBy("nivel_alerta")
    .agg(count("*").alias("quantidade_alertas"))
    .orderBy("nivel_alerta")
)

display(
    alertas.select(
        spark_sum("flag_valor_alto").alias("valor_alto"),
        spark_sum("flag_conta_inativa").alias("conta_inativa"),
        spark_sum("flag_cliente_alto_risco").alias("cliente_alto_risco"),
        spark_sum("flag_fora_horario").alias("fora_horario"),
        spark_sum("flag_multiplas_transacoes").alias("multiplas_transacoes")
    )
)

# MAGIC %md
# MAGIC ## Explicação para entrevista
# MAGIC Esta camada mostra como transformar dados técnicos em uma visão de negócio,
# MAGIC permitindo que compliance acompanhe riscos por severidade e motivo.
