# 5. Pitch — apresentação de aproximadamente 3 minutos

Olá! Este projeto se chama **Edu — Assistente Financeiro Educacional**.

O problema que ele busca resolver é a dificuldade que muitas pessoas encontram para compreender conceitos básicos de finanças pessoais e analisar suas próprias receitas e despesas. Muitas vezes, informações financeiras aparecem com termos técnicos ou explicações genéricas, o que dificulta transformar conhecimento em decisões mais conscientes.

A solução é um assistente virtual que conversa em português e explica temas como orçamento, reserva de emergência, juros, dívidas, renda fixa e diversificação. Além disso, ele consegue analisar um pequeno conjunto de transações e mostrar quanto entrou, quanto saiu, qual é o saldo e quais categorias concentram as despesas.

O funcionamento é dividido em etapas. Primeiro, a pessoa escreve uma pergunta na interface construída com Streamlit. O sistema procura informações relacionadas em uma base de conhecimento local, armazenada em JSON. Quando a pergunta envolve gastos, o Python também calcula os valores diretamente a partir de um arquivo CSV. Esses dados são organizados em um contexto e enviados ao modelo Qwen 2.5 3B, executado localmente pelo Ollama. O modelo gera uma resposta em linguagem natural, e a aplicação informa quais fontes foram consultadas.

Um ponto importante do projeto é a confiabilidade. O Edu não deve inventar taxas atuais, números ou informações que não estejam na base. Quando não encontra conteúdo suficiente, ele deve informar essa limitação. Também não recomenda ações, fundos ou outros investimentos específicos: seu papel é educativo. Os dados financeiros utilizados na demonstração são fictícios.

A aplicação foi organizada em módulos para separar interface, busca de conhecimento, análise de transações e instruções do modelo. Também foram criados testes automatizados para verificar a recuperação de artigos, os cálculos financeiros e o comportamento diante de perguntas fora do escopo.

Como evolução, o projeto poderia receber uma base maior, busca semântica, importação segura de arquivos e uma avaliação mais ampla das respostas. Mesmo como protótipo, ele demonstra como combinar Python, dados estruturados e IA generativa para resolver uma necessidade real de forma simples e consciente.

Esse é o Edu: um assistente que não decide pela pessoa, mas ajuda a entender melhor as informações disponíveis.
