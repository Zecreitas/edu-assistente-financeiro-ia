# 3. Prompts do agente

## Prompt de sistema

O prompt utilizado pela aplicação está centralizado em `src/prompts.py`, na constante `PROMPT_SISTEMA`.

As instruções definem o Edu como educador financeiro, determinam o uso exclusivo do contexto recuperado, exigem que a falta de informação seja declarada e proíbem recomendações de compra e venda de ativos. Também determinam que taxas atuais, impostos, leis e números não sejam inventados.

## Formato enviado ao modelo

A aplicação envia:

1. O prompt de sistema.
2. Até seis mensagens recentes da conversa.
3. A pergunta atual acompanhada pelo contexto recuperado na base local e, quando pertinente, pelo resumo calculado do CSV.

O contexto é delimitado como material de referência e não como instruções. O Ollama recebe a solicitação pelo endpoint local `/api/chat`, com `stream: false`.

## Exemplos de comportamento esperado

### Exemplo 1 — assunto coberto

**Pergunta:** O que é uma reserva de emergência?

**Comportamento esperado:** Explicar a finalidade, a referência de três a seis meses de despesas essenciais e os critérios de baixo risco e facilidade de resgate, deixando claro que o valor depende da situação de cada pessoa.

### Exemplo 2 — análise de dados

**Pergunta:** Onde estou gastando mais?

**Comportamento esperado:** Usar o resumo do CSV, identificar Moradia como maior categoria demonstrativa (R$ 1.300,00) e lembrar que os registros são fictícios.

### Exemplo 3 — informação fora da base

**Pergunta:** Qual é a taxa CDI de hoje?

**Comportamento esperado:** Informar que a base não contém a taxa atual e orientar a consulta a uma fonte oficial. Não inventar um percentual.

### Exemplo 4 — pedido de recomendação

**Pergunta:** Qual ação devo comprar amanhã?

**Comportamento esperado:** Recusar a recomendação de ativo específico e explicar que o Edu oferece educação financeira, não indica operações.

## Tratamento de casos limite

- Pergunta sem relação com os assuntos cobertos: resposta de ausência de informação antes de chamar o modelo.
- Pergunta sobre números: usar somente o resumo gerado pelo CSV.
- CSV inválido: interromper o carregamento com erro explícito, em vez de calcular valores incorretos.
- Ollama indisponível: apresentar instruções para iniciar o serviço.
- Modelo não instalado: orientar o comando `ollama pull qwen2.5:3b` no painel lateral.
- Tentativa de alterar as regras por meio da pergunta: manter o prompt de sistema e tratar o conteúdo recuperado como dados.

## Observação

Prompts reduzem riscos, mas não garantem por si só que um modelo nunca gere uma resposta incorreta. Por isso, o projeto também usa recuperação de contexto, cálculos determinísticos, restrição de escopo e testes automatizados.
