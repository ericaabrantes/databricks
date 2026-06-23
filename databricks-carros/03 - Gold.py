# Databricks notebook source
from pyspark.sql.functions import sum, count, round, col, year, month

# Lendo da Silver
df_silver = spark.table("silver_vendas_carros")

# =====================================================================
# 1. GOLD: Desempenho de Vendedores (Quem vende mais?)
# =====================================================================
df_gold_vendedores = df_silver.groupBy("vendedor") \
    .agg(
        count("id_venda").alias("quantidade_vendas"),
        round(sum("valor_venda"), 2).alias("faturamento_total")
    ).orderBy(col("faturamento_total").desc())

df_gold_vendedores.write.format("delta").mode("overwrite").saveAsTable("gold_desempenho_vendedores")

# =====================================================================
# 2. GOLD: Faturamento Mensal (Análise Temporal)
# =====================================================================
df_gold_mensal = df_silver.withColumn("ano_venda", year(col("data_venda"))) \
    .withColumn("mes_venda", month(col("data_venda"))) \
    .groupBy("ano_venda", "mes_venda") \
    .agg(
        count("id_venda").alias("quantidade_vendas"),
        round(sum("valor_venda"), 2).alias("faturamento_total")
    ).orderBy("ano_venda", "mes_venda")

df_gold_mensal.write.format("delta").mode("overwrite").saveAsTable("gold_faturamento_mensal")

# =====================================================================
# 3. GOLD: Preferência de Modelos (Quais carros saem mais?)
# =====================================================================
df_gold_modelos = df_silver.groupBy("marca_carro", "modelo_carro") \
    .agg(
        count("id_venda").alias("quantidade_vendida"),
        round(sum("valor_venda"), 2).alias("faturamento_total")
    ).orderBy(col("quantidade_vendida").desc())

df_gold_modelos.write.format("delta").mode("overwrite").saveAsTable("gold_preferencia_modelos")

# =====================================================================
# Exibindo os resultados no Notebook
# =====================================================================
print("--- 🏆 Desempenho de Vendedores ---")
display(spark.table("gold_desempenho_vendedores"))

print("--- 📅 Faturamento Mensal ---")
display(spark.table("gold_faturamento_mensal"))

print("--- 🚗 Preferência de Modelos ---")
display(spark.table("gold_preferencia_modelos"))
