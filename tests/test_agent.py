"""
Testes unitários e de validação de casos de borda para o FourSeasonsAgent.
"""

import unittest
from src.agent_client import consultar_agente


class TestFourSeasonsAgent(unittest.TestCase):
    def test_mensagem_vazia_deve_lancar_erro(self):
        """Garante que mensagens vazias sejam bloqueadas antes de consumir tokens na API."""
        with self.assertRaises(ValueError):
            consultar_agente("")

    def test_mensagem_apenas_espacos_deve_lancar_erro(self):
        """Garante que strings contendo apenas espaços sejam rejeitadas."""
        with self.assertRaises(ValueError):
            consultar_agente("     ")


if __name__ == "__main__":
    unittest.main()
