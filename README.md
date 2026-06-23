# Banking Compliance Databricks Pipeline

Projeto de Engenharia de Dados Cloud criado para demonstrar competências exigidas em uma vaga de Engenheiro(a) de Dados Cloud Sr com foco em Databricks, PySpark, Delta Lake, Unity Catalog, Workflows, testes e compliance.

## Objetivo do projeto

Simular um pipeline de dados de uma instituição financeira que processa dados de clientes, contas e transações para identificar possíveis alertas de compliance.

O projeto utiliza a arquitetura Medallion:

- **Bronze:** ingestão dos dados brutos.
- **Silver:** padronização, limpeza, tipagem e enriquecimento.
- **Gold:** aplicação de regras de compliance e geração de alertas auditáveis.

## Principais tecnologias simuladas

- Databricks
- Apache Spark
- PySpark
- Delta Lake
- Unity Catalog
- Databricks Workflows
- Python
- Pytest
- GitHub
- GitHub Copilot
- Cloud Data Lake

## Problema de negócio

Instituições financeiras precisam monitorar transações para identificar possíveis riscos, fraudes, movimentações indevidas, contas inativas movimentando valores e clientes com perfil de risco elevado.

Este projeto demonstra como estruturar um pipeline de dados confiável, rastreável e preparado para auditoria.

## Estrutura do projeto

```text
banking-compliance-databricks-pipeline/
├── data/raw/
├── notebooks/
├── src/
├── tests/
├── docs/
├── workflows/
└── dashboards/
```

## Como explicar para recrutadores

Este projeto demonstra uma solução completa de engenharia de dados aplicada a compliance bancário. A ingestão é realizada na camada Bronze, os dados são tratados e padronizados na camada Silver, e as regras de risco são aplicadas na camada Gold. O resultado é uma tabela de alertas de compliance pronta para auditoria, consumo analítico e monitoramento.

## Regras de compliance implementadas

- Transações acima de R$ 10.000.
- Movimentação em conta inativa.
- Cliente com perfil de risco alto.
- Transações fora do horário comercial.
- Múltiplas transações no mesmo dia.

## Como rodar no Databricks

1. Criar um workspace no Databricks.
2. Criar um cluster.
3. Fazer upload da pasta `data/raw`.
4. Importar os arquivos da pasta `notebooks`.
5. Executar os notebooks na ordem:
   - `01_ingestao_bronze.py`
   - `02_transformacao_silver.py`
   - `03_regras_compliance_gold.py`
   - `04_relatorio_auditoria.py`
6. Criar um Workflow no Databricks usando o arquivo `workflows/databricks_workflow.json` como referência.

## Como rodar localmente para estudo

O código foi escrito com foco em Databricks. Para rodar localmente, é necessário ter PySpark instalado:

```bash
pip install -r requirements.txt
pytest
```

## Diferenciais do projeto

- Simula um caso real de uma instituição financeira.
- Aplica arquitetura Medallion.
- Usa conceitos de Delta Lake.
- Inclui governança com Unity Catalog.
- Possui testes automatizados.
- Possui documentação voltada para entrevista técnica.
- Explica cada etapa para recrutadores e líderes técnicos.

## Pitch rápido

Desenvolvi um pipeline de compliance bancário utilizando Databricks, PySpark e Delta Lake. O projeto simula a ingestão, tratamento e análise de dados de clientes, contas e transações, aplicando regras de risco para gerar alertas auditáveis. A arquitetura segue o padrão Bronze, Silver e Gold, com foco em governança, rastreabilidade, qualidade de dados e automação com Databricks Workflows.
