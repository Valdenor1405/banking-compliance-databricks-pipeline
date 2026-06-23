# Arquitetura do Projeto

## Visão geral

O projeto simula uma arquitetura moderna de dados para compliance bancário usando Databricks.

## Camada Bronze

Responsável por armazenar os dados brutos exatamente como chegaram.

**Por que isso é importante?**

Porque permite rastreabilidade, auditoria e reprocessamento em caso de erro.

## Camada Silver

Responsável por limpar, padronizar e enriquecer os dados.

Nesta etapa são tratados:

- Tipos de dados.
- Datas.
- CPF.
- Status de contas.
- Relacionamento entre clientes, contas e transações.

## Camada Gold

Responsável por aplicar regras de negócio e entregar dados prontos para consumo.

Nesta camada são criados:

- Alertas de compliance.
- Score de risco.
- Nível de severidade.
- Visões para auditoria.

## Delta Lake

O Delta Lake foi escolhido porque oferece:

- Transações ACID.
- Versionamento.
- Time Travel.
- Melhor confiabilidade.
- Controle de schema.

## Unity Catalog

O projeto foi estruturado pensando em Unity Catalog para:

- Governança centralizada.
- Controle de acesso.
- Auditoria.
- Organização por catálogo, schema e tabela.

Exemplo conceitual:

```sql
CREATE CATALOG banking;
CREATE SCHEMA banking.compliance;
GRANT SELECT ON SCHEMA banking.compliance TO `grupo_auditoria`;
```

## Databricks Workflows

Os notebooks podem ser orquestrados na sequência:

1. Ingestão Bronze.
2. Transformação Silver.
3. Regras Gold.
4. Relatório de Auditoria.
