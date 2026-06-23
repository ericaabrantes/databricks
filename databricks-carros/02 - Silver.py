# Databricks notebook source
from pyspark.sql.functions import col, to_date

# Lendo da Bronze
df_bronze = spark.table("bronze_vendas_carros")

# Transformações: Converter string para Date e filtrar valores consistentes
df_silver = df_bronze.withColumn("data_venda", to_date(col("data_venda"))) \
                     .filter(col("valor_venda") > 0) \
                     .dropDuplicates(["id_venda"])

# Salvando na Silver
df_silver.write.format("delta").mode("overwrite").saveAsTable("silver_vendas_carros")

print("Dados limpos e salvos na camada Silver.")
