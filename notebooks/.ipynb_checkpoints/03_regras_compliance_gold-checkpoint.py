# Databricks notebook source
# MAGIC %md
# MAGIC # 03 - Regras de Compliance Gold
# MAGIC
# MAGIC Esta etapa aplica regras de negócio para identificar transações suspeitas.
# MAGIC A camada Gold entrega informação pronta para auditoria e consumo por áreas de negócio.

from pyspark.sql.functions import col, when, hour, count, concat_ws, lit

silver_path = "/mnt/datalake/silver/banking_compliance"
gold_path = "/mnt/datalake/gold/banking_compliance"

df = spark.read.format("delta").load(f"{silver_path}/transacoes_enriquecidas")

transacoes_por_dia = (
    df.groupBy("conta_id", "data_transacao")
    .agg(count("*").alias("qtd_transacoes_dia"))
)

df_compliance = (
    df.join(transacoes_por_dia, ["conta_id", "data_transacao"], "left")
    .withColumn("flag_valor_alto", when(col("valor") > 10000, lit(1)).otherwise(lit(0)))
    .withColumn("flag_conta_inativa", when(col("status_conta") == "inativa", lit(1)).otherwise(lit(0)))
    .withColumn("flag_cliente_alto_risco", when(col("perfil_risco") == "alto", lit(1)).otherwise(lit(0)))
    .withColumn("flag_fora_horario", when((hour(col("timestamp_transacao")) < 8) | (hour(col("timestamp_transacao")) > 18), lit(1)).otherwise(lit(0)))
    .withColumn("flag_multiplas_transacoes", when(col("qtd_transacoes_dia") >= 3, lit(1)).otherwise(lit(0)))
    .withColumn(
        "score_risco",
        col("flag_valor_alto") * 30 +
        col("flag_conta_inativa") * 40 +
        col("flag_cliente_alto_risco") * 20 +
        col("flag_fora_horario") * 10 +
        col("flag_multiplas_transacoes") * 15
    )
    .withColumn(
        "nivel_alerta",
        when(col("score_risco") >= 70, "critico")
        .when(col("score_risco") >= 40, "alto")
        .when(col("score_risco") >= 20, "medio")
        .otherwise("baixo")
    )
)

alertas = df_compliance.filter(col("score_risco") >= 20)

alertas.write.format("delta").mode("overwrite").save(f"{gold_path}/alertas_compliance")

# MAGIC %md
# MAGIC ## Resultado esperado
# MAGIC Tabela Gold com alertas de compliance, score de risco e nível de severidade.
