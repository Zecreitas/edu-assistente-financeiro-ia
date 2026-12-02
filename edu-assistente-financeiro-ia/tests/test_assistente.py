"""Testes unitários da busca e da análise financeira demonstrativa."""

import unittest
from decimal import Decimal

from src.assistente import (
    buscar_conhecimento,
    calcular_resumo_transacoes,
    carregar_base_conhecimento,
    carregar_transacoes,
    formatar_contexto_transacoes,
    formatar_reais,
    pergunta_sobre_transacoes,
    responder_pergunta,
)


class TesteBaseConhecimento(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.base = carregar_base_conhecimento()

    def test_encontra_reserva_de_emergencia(self):
        resultados = buscar_conhecimento("Como montar uma reserva de emergência?", self.base)
        self.assertTrue(resultados)
        self.assertEqual(resultados[0]["id"], "reserva_emergencia")

    def test_nao_retorna_artigo_para_assunto_sem_relacao(self):
        resultados = buscar_conhecimento("Como está o clima em Porto Alegre?", self.base)
        self.assertEqual(resultados, [])

    def test_limita_quantidade_de_resultados(self):
        resultados = buscar_conhecimento("investimentos risco renda fixa", self.base, limite=2)
        self.assertLessEqual(len(resultados), 2)


class TesteTransacoes(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.transacoes = carregar_transacoes()

    def test_calcula_receitas_despesas_e_saldo(self):
        resumo = calcular_resumo_transacoes(self.transacoes)
        self.assertEqual(resumo["receitas"], Decimal("3500.00"))
        self.assertEqual(resumo["despesas"], Decimal("2264.40"))
        self.assertEqual(resumo["saldo"], Decimal("1235.60"))

    def test_categoria_com_maior_despesa(self):
        resumo = calcular_resumo_transacoes(self.transacoes)
        self.assertEqual(resumo["despesas_por_categoria"][0][0], "Moradia")
        self.assertEqual(resumo["despesas_por_categoria"][0][1], Decimal("1300.00"))

    def test_formata_valor_em_reais(self):
        self.assertEqual(formatar_reais(Decimal("1234.5")), "R$ 1.234,50")

    def test_contexto_identifica_dados_ficticios(self):
        contexto = formatar_contexto_transacoes(self.transacoes)
        self.assertIn("fictício", contexto)
        self.assertIn("R$ 2.264,40", contexto)

    def test_detecta_pergunta_sobre_gastos(self):
        self.assertTrue(pergunta_sobre_transacoes("Onde estou gastando mais?"))

    def test_nao_classifica_pergunta_generica_como_analise_de_dados(self):
        self.assertFalse(pergunta_sobre_transacoes("O que é juros compostos?"))

    def test_detecta_variacao_do_verbo_gastar(self):
        self.assertTrue(pergunta_sobre_transacoes("Quanto estou gastando com alimentação?"))


class TesteLimitesDoAgente(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.base = carregar_base_conhecimento()
        cls.transacoes = carregar_transacoes()

    def test_informa_quando_nao_ha_contexto(self):
        resultado = responder_pergunta(
            pergunta="Qual é a previsão do tempo para amanhã?",
            historico=[],
            base=self.base,
            transacoes=self.transacoes,
        )
        self.assertIn("Não encontrei informação suficiente", resultado["resposta"])
        self.assertEqual(resultado["fontes"], [])

    def test_responde_apresentacao_sem_chamar_modelo(self):
        resultado = responder_pergunta(
            pergunta="Quem é você?",
            historico=[],
            base=self.base,
            transacoes=self.transacoes,
        )
        self.assertIn("Sou o Edu", resultado["resposta"])


if __name__ == "__main__":
    unittest.main()
