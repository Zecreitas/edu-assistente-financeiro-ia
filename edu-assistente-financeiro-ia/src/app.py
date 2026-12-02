"""Interface web do Edu construída com Streamlit."""

import sys
from pathlib import Path

import streamlit as st
import requests

RAIZ_PROJETO = Path(__file__).resolve().parents[1]
if str(RAIZ_PROJETO) not in sys.path:
    sys.path.insert(0, str(RAIZ_PROJETO))

from src.assistente import (
    OLLAMA_MODELO_PADRAO,
    OLLAMA_URL_PADRAO,
    calcular_resumo_transacoes,
    carregar_base_conhecimento,
    carregar_transacoes,
    formatar_reais,
    responder_pergunta,
    verificar_ollama,
)

st.set_page_config(
    page_title="Edu | Assistente Financeiro",
    page_icon="📚",
    layout="centered",
)

st.title("Edu — Assistente Financeiro")
st.caption("Educação financeira simples, com respostas baseadas em uma base de conhecimento local.")
st.warning(
    "Este é um projeto demonstrativo. As transações são fictícias; o Edu não é consultor financeiro "
    "e não recomenda investimentos."
)

base_conhecimento = carregar_base_conhecimento()
transacoes = carregar_transacoes()
resumo = calcular_resumo_transacoes(transacoes)

with st.sidebar:
    st.subheader("Status do assistente")
    ollama_ok, mensagem_status = verificar_ollama(OLLAMA_URL_PADRAO, OLLAMA_MODELO_PADRAO)
    if ollama_ok:
        st.success(mensagem_status)
    else:
        st.error(mensagem_status)

    st.divider()
    st.subheader("Dados demonstrativos")
    st.metric("Receitas", formatar_reais(resumo["receitas"]))
    st.metric("Despesas", formatar_reais(resumo["despesas"]))
    st.metric("Saldo", formatar_reais(resumo["saldo"]))
    st.caption("Valores fictícios do arquivo data/transacoes_exemplo.csv.")

    st.divider()
    if st.button("Limpar conversa", use_container_width=True):
        st.session_state.mensagens = []
        st.rerun()

if "mensagens" not in st.session_state:
    st.session_state.mensagens = [
        {
            "role": "assistant",
            "content": (
                "Olá! Sou o Edu. Posso explicar conceitos de finanças pessoais ou analisar os dados "
                "demonstrativos deste projeto. O que você gostaria de entender?"
            ),
            "fontes": [],
            "usou_transacoes": False,
        }
    ]

for mensagem in st.session_state.mensagens:
    with st.chat_message(mensagem["role"]):
        st.markdown(mensagem["content"])
        if mensagem.get("fontes"):
            st.caption("Base consultada: " + "; ".join(mensagem["fontes"]))
        if mensagem.get("usou_transacoes"):
            st.caption("Dados consultados: transacoes_exemplo.csv (fictícios).")

pergunta = st.chat_input("Digite sua pergunta sobre finanças pessoais...")
if pergunta:
    st.session_state.mensagens.append({"role": "user", "content": pergunta})
    with st.chat_message("user"):
        st.markdown(pergunta)

    with st.chat_message("assistant"):
        with st.spinner("Consultando a base de conhecimento..."):
            historico = [
                {"role": item["role"], "content": item["content"]}
                for item in st.session_state.mensagens[:-1]
            ]
            try:
                resultado = responder_pergunta(
                    pergunta=pergunta,
                    historico=historico,
                    base=base_conhecimento,
                    transacoes=transacoes,
                    url=OLLAMA_URL_PADRAO,
                    modelo=OLLAMA_MODELO_PADRAO,
                )
                resposta_texto = resultado["resposta"]
                st.markdown(resposta_texto)
                if resultado["fontes"]:
                    st.caption("Base consultada: " + "; ".join(resultado["fontes"]))
                if resultado["usou_transacoes"]:
                    st.caption("Dados consultados: transacoes_exemplo.csv (fictícios).")
                st.session_state.mensagens.append(
                    {
                        "role": "assistant",
                        "content": resposta_texto,
                        "fontes": resultado["fontes"],
                        "usou_transacoes": resultado["usou_transacoes"],
                    }
                )
            except requests.exceptions.ConnectionError:
                resposta_texto = (
                    "Não consegui conectar ao Ollama. Verifique se o Ollama está instalado e em execução "
                    "com `ollama serve`."
                )
                st.error(resposta_texto)
                st.session_state.mensagens.append({"role": "assistant", "content": resposta_texto})
            except requests.exceptions.Timeout:
                resposta_texto = "O modelo demorou demais para responder. Tente novamente."
                st.error(resposta_texto)
                st.session_state.mensagens.append({"role": "assistant", "content": resposta_texto})
            except requests.exceptions.HTTPError as erro:
                resposta_texto = (
                    "A API do Ollama retornou um erro HTTP. Confira se o modelo configurado está instalado "
                    f"e tente novamente. Detalhe técnico: {erro}"
                )
                st.error(resposta_texto)
                st.session_state.mensagens.append({"role": "assistant", "content": resposta_texto})
            except (RuntimeError, ValueError) as erro:
                resposta_texto = f"Não foi possível gerar a resposta: {erro}"
                st.error(resposta_texto)
                st.session_state.mensagens.append({"role": "assistant", "content": resposta_texto})
