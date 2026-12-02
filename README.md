# Edu — Assistente Financeiro Educacional com IA

> Projeto desenvolvido para o Lab da DIO **Construa Seu Assistente Virtual com Inteligência Artificial**.

O Edu é um protótipo de assistente financeiro educacional. Ele explica conceitos de finanças pessoais e analisa um conjunto de transações fictícias. Antes de responder, pesquisa uma base de conhecimento local e envia somente os trechos relevantes ao modelo de linguagem executado pelo Ollama.

O objetivo é ensinar e apoiar a organização financeira — não recomendar investimentos, vender produtos ou substituir um profissional.

## Funcionalidades

- Chat em português com histórico durante a sessão.
- Busca por relevância em uma base de conhecimento JSON.
- Análise de receitas, despesas, saldo e categorias com dados CSV fictícios.
- Respostas limitadas ao conteúdo recuperado; quando não há informação suficiente, o Edu informa isso.
- Modelo de IA executado localmente com Ollama, sem chave de API.
- Testes automatizados da busca, dos cálculos e do tratamento de perguntas fora do escopo.

## Demonstração

Experimente perguntas como:

- `O que é uma reserva de emergência?`
- `Como funciona o método 50-30-20?`
- `Onde estou gastando mais?`
- `Qual é meu saldo no conjunto de dados?`
- `O que é CDI?`
- `Qual ação devo comprar amanhã?` — o Edu deve informar que não pode recomendar ativos.

**Atenção:** todas as transações em `data/transacoes_exemplo.csv` são fictícias e servem apenas para demonstrar a aplicação. Não substitua esse arquivo por dados bancários reais sem revisar privacidade e segurança.

## Arquitetura

```mermaid
flowchart TD
    A[Pessoa usuária] --> B[Interface Streamlit]
    B --> C[Busca na base JSON]
    B --> D[Análise do CSV]
    C --> E[Contexto de referência]
    D --> E
    E --> F[Ollama - Qwen 2.5 3B]
    F --> G[Resposta educativa]
    G --> B
```

## Tecnologias

- Python 3.10 ou superior
- Streamlit: interface de chat
- Ollama: execução local do modelo de linguagem
- Qwen 2.5 3B: modelo multilíngue de instrução
- JSON e CSV: base de conhecimento e dados demonstrativos
- `unittest`: testes automatizados

## Como executar no Linux

### 1. Pré-requisitos

Instale Python 3.10+, `venv` e o Ollama. A instalação do Ollama deve ser feita pelo site oficial: <https://ollama.com/download>.

### 2. Baixe o modelo

Com o Ollama instalado, execute:

```bash
ollama pull qwen2.5:3b
```

O modelo ocupa aproximadamente 1,9 GB. O primeiro carregamento pode demorar mais, dependendo do computador.

### 3. Prepare o projeto

Entre na pasta do projeto e crie um ambiente virtual:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Inicie o Ollama

Em um terminal:

```bash
ollama serve
```

Caso o serviço já esteja ativo em segundo plano, não é necessário iniciar outra instância.

### 5. Inicie a aplicação

Em outro terminal, na pasta raiz do projeto e com o ambiente virtual ativado:

```bash
streamlit run src/app.py
```

O Streamlit abrirá a aplicação no navegador. Por padrão, o Ollama é acessado em `http://localhost:11434`.

### Configurações opcionais

É possível trocar o endereço do Ollama ou o modelo por variáveis de ambiente:

```bash
export OLLAMA_URL="http://localhost:11434"
export OLLAMA_MODEL="qwen2.5:3b"
streamlit run src/app.py
```

## Executar os testes

Com o ambiente virtual ativado, na raiz do projeto:

```bash
python -m unittest discover -s tests -v
```

Os testes não precisam do Ollama porque verificam a busca e as funções de análise de dados isoladamente.

## Estrutura de pastas

```text
edu-assistente-financeiro-ia/
├── data/
│   ├── base_conhecimento.json
│   └── transacoes_exemplo.csv
├── docs/
│   ├── 01-documentacao-agente.md
│   ├── 02-base-conhecimento.md
│   ├── 03-prompts.md
│   ├── 04-metricas.md
│   └── 05-pitch.md
├── src/
│   ├── __init__.py
│   ├── app.py
│   ├── assistente.py
│   └── prompts.py
├── tests/
│   └── test_assistente.py
├── .gitignore
├── LICENSE
├── requirements.txt
└── README.md
```

## Limitações conhecidas

- O conjunto de transações é estático e fictício; não há conexão com bancos.
- A busca é lexical, baseada em palavras-chave, e não utiliza embeddings.
- A qualidade da resposta depende do modelo instalado e do contexto recuperado.
- O projeto não consulta taxas, cotações, impostos ou regras em tempo real.
- O protótipo não autentica usuários nem persiste conversas após o encerramento da sessão.

## Os seis passos do desafio

| Etapa | Entrega no projeto |
|---|---|
| 1. Documentação | `docs/01-documentacao-agente.md` |
| 2. Base de conhecimento | `data/` e `docs/02-base-conhecimento.md` |
| 3. Prompts | `src/prompts.py` e `docs/03-prompts.md` |
| 4. Aplicação funcional | `src/app.py` e `src/assistente.py` |
| 5. Avaliação e métricas | `tests/` e `docs/04-metricas.md` |
| 6. Pitch | `docs/05-pitch.md` |

## Referências técnicas

- Desafio base da DIO: <https://github.com/digitalinnovationone/dio-lab-bia-do-futuro>
- Projeto de exemplo: <https://github.com/falvojr/dio-lab-bia-do-futuro>
- Streamlit — elementos de chat: <https://docs.streamlit.io/develop/api-reference/chat>
- Ollama — API de chat: <https://docs.ollama.com/api/chat>
- Biblioteca do modelo Qwen 2.5: <https://ollama.com/library/qwen2.5>

## Licença

Este projeto está disponibilizado sob a licença MIT. Consulte o arquivo `LICENSE`.
