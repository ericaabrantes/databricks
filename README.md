# 🚗 Concessionária Data Pipeline: Do Dado Bruto à Inteligência Artificial no Databricks 🌸☕

Bem-vindo(a) ao repositório do projeto **Concessionária Data Pipeline**! 

Este projeto demonstra a construção de uma plataforma de dados *End-to-End* utilizando **Databricks**, aplicando as melhores práticas de Engenharia de Dados para simular o ecossistema analítico completo de uma concessionária de veículos. 

Como Engenheira de Dados, meu objetivo aqui foi ir além do ETL tradicional, garantindo governança, consistência nas regras de negócio através de uma Camada Semântica (*Metrics as Code*) e entregando valor direto ao usuário final com Dashboards interativos e IA Generativa (Databricks Genie).

## 🏗️ Arquitetura do Projeto

O pipeline foi construído seguindo a **Arquitetura Medalhão (Medallion Architecture)** e expandido para o consumo de BI e IA:

1. **Ingestão e Geração de Dados:** Utilização de Python e biblioteca `Faker` (PySpark) para gerar um dataset realista e único de 1.000 vendas de carros.
2. **Camada Bronze (Raw):** Armazenamento dos dados brutos em formato Delta Lake, garantindo histórico e linhagem.
3. **Camada Silver (Cleansed):** Limpeza, tipagem de dados (conversão de datas) e remoção de inconsistências.
4. **Camada Gold (Curated):** Criação de tabelas agregadas focadas em responder a perguntas de negócio (Desempenho de Vendedores, Sazonalidade Mensal, Preferência de Modelos).
5. **Camada Semântica (Semantic Layer):** Configuração de *Metric Views* via YAML (Unity Catalog), centralizando as regras de cálculo (ex: Ticket Médio) para garantir *Single Source of Truth* (SSOT).
6. **Consumo e Databricks AI/BI:**
    * **Dashboards:** Painéis interativos focados em KPIs e análise temporal.
    * **Databricks Genie:** Agente de IA configurado para responder perguntas de negócio em linguagem natural (Português), sem uso de jargões técnicos, consultando diretamente a camada semântica.

## 🛠️ Tecnologias Utilizadas

* **Databricks Platform** (Workspace, Notebooks)
* **Apache Spark / PySpark** (Processamento Distribuído)
* **Python** (`random`, `Faker`, `datetime`)
* **Delta Lake** (Armazenamento ACID)
* **Unity Catalog** (Governança e Catálogo de Dados)
* **YAML** (Metrics as Code / Semantic Layer)
* **Databricks AI/BI & Genie** (Visualização de Dados e IA)

## 🚀 Como Executar

1. Importe o notebook `bronze` para o seu workspace do Databricks.
2. Certifique-se de instalar a biblioteca dependente executando `%pip install faker` na primeira célula.
3. Execute o fluxo do notebook para gerar os dados e popular as camadas Bronze, Silver e Gold.
4. No Unity Catalog, aplique o arquivo `metrics.yaml` apontando para a sua tabela Silver.
5. Crie um novo Dashboard no Databricks apontando para a Metric View recém-criada.

## 👩🏻‍💻 Autora

**Érica Abrantes Ignatios**
*Data Engineer* Apaixonada por transformar dados em valor de forma estruturada, performática e com aquele toque *cozy*. ☕💻

---
*Se você gostou deste projeto, deixe uma ⭐ no repositório!*
