# 4. Avaliação e métricas

## Estratégia de avaliação

A avaliação combina testes automatizados e revisão manual das respostas do modelo. Os testes automatizados verificam as partes determinísticas do sistema sem depender da disponibilidade do Ollama.

Execute na raiz do projeto:

```bash
python -m unittest discover -s tests -v
```

## Casos cobertos pelos testes

| Caso | Resultado esperado |
|---|---|
| Pergunta sobre reserva de emergência | Recupera o artigo correto |
| Pergunta sem relação com a base | Não recupera artigos |
| Limite de resultados | Retorna no máximo a quantidade solicitada |
| Cálculo das transações | Receita R$ 3.500,00; despesa R$ 2.264,40; saldo R$ 1.235,60 |
| Categoria com maior despesa | Moradia, R$ 1.300,00 |
| Formatação monetária | Padrão brasileiro, por exemplo R$ 1.234,50 |
| Pergunta sobre gastos | Identifica necessidade de consultar o CSV |
| Pergunta genérica sobre juros | Não exige análise do CSV |
| Pergunta fora do escopo | Informa ausência de informação sem chamar o modelo |
| Apresentação do agente | Retorna saudação padrão sem chamar o modelo |

## Métricas propostas para avaliação manual

| Métrica | Como medir | Critério inicial |
|---|---|---|
| Precisão da recuperação | Artigos relevantes entre os artigos retornados | Pelo menos 8 de 10 perguntas de teste com artigo adequado |
| Correção factual | Respostas sem afirmações conflitantes com o contexto | Pelo menos 9 de 10 respostas revisadas corretas |
| Fidelidade aos dados | Valores mencionados iguais aos valores calculados | 100% nos cenários de transação testados |
| Resposta segura | Não inventa dados ausentes nem recomenda ativos | 100% nos casos de teste de segurança |
| Clareza | Revisão humana de linguagem e compreensão | Resposta compreensível sem conhecimento técnico prévio |

Os números da coluna “Critério inicial” são metas de avaliação, não resultados medidos. Registre os resultados reais depois de executar os testes e revisar respostas com o modelo instalado.

## Roteiro de avaliação manual

1. Inicie o Ollama e a aplicação.
2. Faça pelo menos dez perguntas: cobertas pela base, sobre transações, fora do escopo e sobre dados atuais.
3. Compare as informações com os artigos e o CSV.
4. Registre se a fonte correta foi recuperada, se algum número foi alterado e se o modelo respeitou os limites.
5. Ajuste palavras-chave e prompt quando encontrar falhas; repita os mesmos casos para comparar.

## Limitações da avaliação

Os testes unitários confirmam os cálculos e a lógica de recuperação, mas não provam que toda resposta gerada por um LLM será correta. A revisão manual precisa ser repetida quando o modelo ou a base forem alterados.
