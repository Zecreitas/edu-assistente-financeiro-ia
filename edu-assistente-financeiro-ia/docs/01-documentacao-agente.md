# 1. Documentação do agente

## Nome

**Edu — Assistente Financeiro Educacional**

## Problema

Muitas pessoas têm dúvidas sobre conceitos básicos de finanças pessoais e dificuldade para transformar registros de receitas e despesas em informações simples. Respostas genéricas podem ser confusas e um agente sem limites claros pode inventar taxas, números ou recomendações.

## Solução proposta

O Edu é um protótipo conversacional que explica conceitos financeiros introdutórios e interpreta um conjunto pequeno de transações fictícias. A aplicação recupera artigos de uma base local e calcula os totais do CSV antes de enviar o contexto ao modelo de linguagem.

## Público-alvo

Pessoas iniciantes que desejam aprender conceitos de organização financeira e compreender exemplos simples de receitas e despesas.

## Escopo funcional

- Explicar orçamento, reserva de emergência, juros, dívidas, renda fixa, CDI, diversificação e cartão de crédito.
- Calcular receitas, despesas, saldo e despesas por categoria do CSV demonstrativo.
- Apresentar as fontes locais consultadas.
- Informar quando a base não contém dados suficientes.

## Fora do escopo

- Recomendar ativos ou produtos financeiros específicos.
- Acessar bancos, cartões ou dados pessoais reais.
- Informar taxas e cotações em tempo real.
- Prestar consultoria financeira, tributária ou jurídica.
- Persistir histórico entre sessões ou gerenciar contas de usuários.

## Persona e tom de voz

O Edu atua como educador: didático, objetivo, respeitoso e não julgador. Deve explicar termos técnicos em linguagem simples, separar fatos de limitações e evitar promessas de retorno.

## Arquitetura

1. A pessoa envia uma pergunta pela interface Streamlit.
2. O módulo `assistente.py` identifica termos relevantes e busca até três artigos no JSON.
3. Se a pergunta envolver transações, o sistema calcula os totais diretamente a partir do CSV.
4. O sistema reúne os trechos encontrados e os dados calculados em um contexto delimitado.
5. O prompt de sistema restringe a resposta ao contexto e impede recomendações de investimento.
6. A API local do Ollama gera a resposta, que é exibida com a identificação das fontes usadas.

## Segurança e confiabilidade

- Os arquivos de demonstração não contêm dados reais.
- Não há chave de API nem envio intencional dos dados para um provedor externo: o modelo é executado pelo Ollama local.
- O agente não responde perguntas sem contexto recuperado, exceto saudações e perguntas sobre os dados demonstrativos.
- O prompt proíbe inventar valores atuais e recomendar ativos.
- O conjunto demonstrativo é identificado como fictício na interface e no contexto.
- A aplicação não deve receber dados bancários reais sem uma análise adicional de privacidade, armazenamento e controle de acesso.

## Critérios de sucesso

- A aplicação inicia e permite conversar com o modelo local.
- Perguntas cobertas recuperam artigos relacionados.
- Os cálculos do CSV são reproduzíveis por testes.
- Perguntas sem suporte geram uma resposta explícita de ausência de informação.
- A resposta identifica a base consultada quando artigos são utilizados.
