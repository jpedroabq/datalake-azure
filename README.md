# Brazilian E-commerce Data Lake

## Objetivo

Construir uma pipeline simples de engenharia de dados usando dados públicos de e-commerce brasileiro, praticando armazenamento em Data Lake, orquestração, transformação e criação de uma camada analítica.

## Fonte dos dados

Dataset público Brazilian E-Commerce Public Dataset by Olist, com pedidos de e-commerce brasileiro.

## Arquitetura

1. O arquivo original foi baixado localmente e mantido sem alterações.
2. Uma amostra de 5.000 pedidos foi preparada para controlar custo.
3. O arquivo original foi enviado para a camada `raw` do ADLS Gen2.
4. O Azure Data Factory copiou o arquivo de `raw` para `bronze`.
5. Um script Python converteu datas, removeu duplicidades, calculou dias de entrega e identificou pedidos atrasados.
6. O resultado tratado foi gravado em Parquet e enviado para `clean`.
7. Um segundo script agregou pedidos por mês e calculou a taxa de atraso.
8. O resumo foi enviado para `curated`.

## Serviços e ferramentas

- Azure Data Lake Storage Gen2
- Azure Data Factory
- Python 3.12
- Pandas
- PyArrow
- CSV
- Parquet

## Estrutura do Data Lake

```text
/datalake
  /raw/olist_orders/olist_orders_sample.csv
  /bronze/olist_orders/olist_orders_copy.csv
  /clean/olist_orders/orders_clean.parquet
  /curated/olist_orders/orders_summary.parquet
