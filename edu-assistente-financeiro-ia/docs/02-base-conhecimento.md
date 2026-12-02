# 2. Base de conhecimento

## Arquivos utilizados

| Arquivo | Formato | Objetivo |
|---|---|---|
| `data/base_conhecimento.json` | JSON | Artigos educativos, títulos, palavras-chave e conteúdo |
| `data/transacoes_exemplo.csv` | CSV | Receitas e despesas fictícias para exercitar cálculos |

## Conteúdo da base JSON

A base contém nove artigos:

1. Método de orçamento 50-30-20.
2. Reserva de emergência.
3. Juros simples e compostos.
4. Organização e priorização de dívidas.
5. Conceito de renda fixa.
6. Diferença entre CDI e Selic.
7. Diversificação e relação entre risco e retorno.
8. Uso consciente do cartão de crédito.
9. Como analisar receitas e despesas.

Cada artigo possui um identificador, título, conjunto de palavras-chave e texto explicativo. A busca normaliza acentos e compara os termos da pergunta com palavras-chave, título e conteúdo. Palavras-chave têm peso maior para priorizar artigos relacionados.

## Conteúdo do CSV

O CSV contém registros ilustrativos de receitas e despesas de novembro de 2026. Campos:

- `data`: data do registro.
- `descricao`: descrição resumida.
- `categoria`: grupo financeiro.
- `tipo`: `receita` ou `despesa`.
- `valor`: valor decimal em reais, sem símbolo monetário.

Os valores são artificiais. O conjunto permite testar soma de receitas, soma de despesas, saldo e agrupamento por categoria. No exemplo incluído, os totais esperados são receita de R$ 3.500,00, despesa de R$ 2.264,40 e saldo de R$ 1.235,60. A maior categoria de despesa é Moradia, com R$ 1.300,00.

## Atualização da base

Para incluir um novo assunto, adicione um objeto ao JSON mantendo os quatro campos obrigatórios (`id`, `titulo`, `palavras_chave` e `conteudo`). Escreva definições claras, evite dados de mercado que mudam frequentemente e indique limitações relevantes.

Para trocar os dados demonstrativos, mantenha as colunas do CSV e use somente informações fictícias ou devidamente anonimizadas. Os valores devem usar ponto como separador decimal, por exemplo `1250.50`.

## Limitações

A recuperação atual é lexical e simples; ela não compreende sinônimos complexos como um mecanismo semântico. A base é estática, não representa aconselhamento profissional e não substitui fontes oficiais para informações atuais. A resposta do modelo ainda precisa ser validada por testes e revisão humana.
