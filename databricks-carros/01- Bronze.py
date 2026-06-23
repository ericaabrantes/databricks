# Databricks notebook source
import random
from datetime import datetime, timedelta
from pyspark.sql.types import StructType, StructField, IntegerType, StringType, DoubleType
from faker import Faker

# 1. Inicializando o Faker com localização para o Brasil
fake = Faker('pt_BR')

# A lista de nomes_clientes foi removida, o Faker fará esse trabalho!

marcas_modelos = {
    "Toyota": ["Corolla", "Hilux", "Yaris", "RAV4"],
    "Honda": ["Civic", "HR-V", "Fit", "CR-V"],
    "Volkswagen": ["Gol", "Polo", "Nivus", "T-Cross", "Jetta"],
    "Chevrolet": ["Onix", "Tracker", "Cruze", "Equinox"],
    "Hyundai": ["HB20", "Creta", "Tucson", "Santa Fe"]
}

vendedores = ["Marcos", "Julia", "Roberto", "Aline"]

# 2. Configurações do gerador
num_registros = 1000 # Quantidade de vendas falsas que você deseja gerar
data_inicio = datetime(2023, 1, 1)
dados_vendas = []

# 3. Laço de repetição para gerar os dados aleatórios
for i in range(num_registros):
    marca = random.choice(list(marcas_modelos.keys()))
    modelo = random.choice(marcas_modelos[marca])
    
    # Gera uma data aleatória nos últimos 365 dias a partir da data_inicio
    dias_aleatorios = random.randint(0, 365)
    data_venda = data_inicio + timedelta(days=dias_aleatorios)
    
    # Cria o dicionário simulando o registro do banco de dados
    venda = {
        "id_venda": i + 1,
        "data_venda": data_venda.strftime("%Y-%m-%d"),
        "nome_cliente": fake.unique.name(), # Garante um nome brasileiro diferente a cada loop
        "marca_carro": marca,
        "modelo_carro": modelo,
        "ano_carro": random.randint(2015, 2024),
        "valor_venda": round(random.uniform(40000.0, 350000.0), 2),
        "vendedor": random.choice(vendedores)
    }
    dados_vendas.append(venda)

# 4. Definição do Schema 
schema = StructType([
    StructField("id_venda", IntegerType(), False),
    StructField("data_venda", StringType(), True),
    StructField("nome_cliente", StringType(), True),
    StructField("marca_carro", StringType(), True),
    StructField("modelo_carro", StringType(), True),
    StructField("ano_carro", IntegerType(), True),
    StructField("valor_venda", DoubleType(), True),
    StructField("vendedor", StringType(), True)
])

# 5. Criação do Spark DataFrame e salvamento na Bronze
df_vendas = spark.createDataFrame(dados_vendas, schema)

df_vendas.write.format("delta").mode("overwrite").saveAsTable("bronze_vendas_carros")

print("Dados gerados com Faker e salvos na camada Bronze com sucesso.")
display(df_vendas)
