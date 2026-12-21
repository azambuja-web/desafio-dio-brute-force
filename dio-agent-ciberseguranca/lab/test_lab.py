"""
Testes do laboratório de SQL Injection (antes e depois da correção).

Rodar a partir da raiz do projeto:
    python3 -m unittest discover -s lab -v
"""

import unittest

import app_corrigido
import app_vulneravel

# Entrada clássica de SQL Injection usada apenas neste laboratório local:
# faz a condição da consulta ficar sempre verdadeira.
ENTRADA_INJECAO_USUARIO = "ana"
ENTRADA_INJECAO_SENHA = "' OR '1'='1"


class TestLoginVulneravel(unittest.TestCase):
    def setUp(self):
        self.banco = app_vulneravel.criar_banco()

    def tearDown(self):
        self.banco.close()

    def test_credenciais_validas_entram(self):
        self.assertIsNotNone(
            app_vulneravel.autenticar(self.banco, "ana", "senha-da-ana")
        )

    def test_senha_errada_nao_entra(self):
        self.assertIsNone(app_vulneravel.autenticar(self.banco, "ana", "errada"))

    def test_injecao_classica_burla_o_login(self):
        # Demonstra a falha: a entrada maliciosa é aceita sem a senha correta.
        self.assertIsNotNone(
            app_vulneravel.autenticar(
                self.banco, ENTRADA_INJECAO_USUARIO, ENTRADA_INJECAO_SENHA
            )
        )


class TestLoginCorrigido(unittest.TestCase):
    def setUp(self):
        self.banco = app_corrigido.criar_banco()

    def tearDown(self):
        self.banco.close()

    def test_credenciais_validas_continuam_entrando(self):
        self.assertIsNotNone(
            app_corrigido.autenticar(self.banco, "ana", "senha-da-ana")
        )

    def test_senha_errada_nao_entra(self):
        self.assertIsNone(app_corrigido.autenticar(self.banco, "ana", "errada"))

    def test_injecao_classica_e_bloqueada(self):
        # A consulta parametrizada trata a entrada como dado, então o login falha.
        self.assertIsNone(
            app_corrigido.autenticar(
                self.banco, ENTRADA_INJECAO_USUARIO, ENTRADA_INJECAO_SENHA
            )
        )

    def test_aspas_na_senha_nao_quebram_a_consulta(self):
        self.assertIsNone(app_corrigido.autenticar(self.banco, "ana", "'"))


if __name__ == "__main__":
    unittest.main()
