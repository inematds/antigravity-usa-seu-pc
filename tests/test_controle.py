import contextlib
import io
import json
import tempfile
import unittest
from pathlib import Path

from controle import ligar, pedido
from controle.__main__ import main


def rodar(*args):
    saida = io.StringIO()
    with contextlib.redirect_stdout(saida):
        codigo = main(list(args))
    return codigo, saida.getvalue()


class Ligar(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.TemporaryDirectory()
        self.cfg = Path(self.dir.name) / "config" / "mcp_config.json"

    def tearDown(self):
        self.dir.cleanup()

    def com_outra(self):
        self.cfg.parent.mkdir(parents=True)
        self.cfg.write_text('{"mcpServers": {"github": {"command": "npx"}}, "tema": "é"}', encoding="utf-8")

    def test_sem_aplicar_nao_grava(self):
        codigo, saida = rodar("ligar", "--driver", "/x/cua-driver", "--config", str(self.cfg))
        self.assertEqual(codigo, 0)
        self.assertFalse(self.cfg.exists())
        self.assertIn("--aplicar", saida)

    def test_preserva_outras_conexoes_e_faz_copia(self):
        self.com_outra()
        antes = self.cfg.read_text(encoding="utf-8")
        rodar("ligar", "--driver", "/x/cua-driver", "--config", str(self.cfg), "--aplicar")
        d = json.loads(self.cfg.read_text(encoding="utf-8"))
        self.assertEqual(d["mcpServers"]["github"], {"command": "npx"})
        self.assertEqual(d["tema"], "é")
        self.assertEqual(d["mcpServers"]["cua-driver"]["args"], ["mcp"])
        copias = list(self.cfg.parent.glob("*.antes-*"))
        self.assertEqual([c.read_text(encoding="utf-8") for c in copias], [antes])

    def test_duas_mudancas_no_mesmo_segundo_guardam_duas_copias(self):
        self.com_outra()
        for nivel in ("olhar", "ajudar"):
            rodar("ligar", "--driver", "/x", "--nivel", nivel, "--config", str(self.cfg), "--aplicar")
        self.assertEqual(len(list(self.cfg.parent.glob("*.antes-*"))), 2)

    def test_rodar_de_novo_nao_muda(self):
        a = ["ligar", "--driver", "/x", "--config", str(self.cfg), "--aplicar"]
        rodar(*a)
        self.assertIn("Nada a mudar", rodar(*a)[1])

    def test_niveis(self):
        olhar = ligar.juntar({}, "/x", "olhar")["mcpServers"]["cua-driver"]["enabledTools"]
        for proibida in ("click", "type_text", "kill_app", "clipboard_read"):
            self.assertNotIn(proibida, olhar)
        ajudar = ligar.juntar({}, "/x", "ajudar")
        self.assertIn("type_text", ajudar["mcpServers"]["cua-driver"]["enabledTools"])
        self.assertNotIn("kill_app", ajudar["mcpServers"]["cua-driver"]["enabledTools"])
        self.assertNotIn("enabledTools", ligar.juntar(ajudar, "/x", "completo")["mcpServers"]["cua-driver"])
        self.assertEqual(ligar.nivel_atual(ajudar), "ajudar")

    def test_json_quebrado_nao_e_tocado(self):
        self.cfg.parent.mkdir(parents=True)
        self.cfg.write_text("{quebrado", encoding="utf-8")
        codigo, saida = rodar("ligar", "--driver", "/x", "--config", str(self.cfg), "--aplicar")
        self.assertEqual(codigo, 1)
        self.assertIn("Nada foi mudado", saida)
        self.assertEqual(self.cfg.read_text(encoding="utf-8"), "{quebrado")

    def test_desligar_so_tira_o_cua(self):
        self.com_outra()
        rodar("ligar", "--driver", "/x", "--config", str(self.cfg), "--aplicar")
        rodar("desligar", "--config", str(self.cfg), "--aplicar")
        self.assertEqual(list(json.loads(self.cfg.read_text(encoding="utf-8"))["mcpServers"]), ["github"])


class Pedido(unittest.TestCase):
    def test_tem_a_frase_que_tira_o_copiar_e_colar(self):
        for lingua, frase in (("pt", "copiar ou colar"), ("en", "copy or paste"), ("es", "copiar ni pegar")):
            self.assertIn(frase, pedido.montar("x", ["Notas"], "y", lingua))

    def test_riscos_por_lingua(self):
        casos = {
            "pagar o boleto da luz": ["dinheiro"], "pay the electricity bill": ["dinheiro"], "comprar con la tarjeta": ["dinheiro"],
            "digite a senha do site": ["senha"], "type my password": ["senha"], "escribe la contraseña": ["senha"],
            "apague as fotos velhas": ["apagar"], "delete old photos": ["apagar"], "borrar las fotos": ["apagar"],
            "envie o e-mail ao cliente": ["enviar"], "send the email": ["enviar"], "enviar el correo": ["enviar"],
        }
        for texto, esperado in casos.items():
            with self.subTest(texto):
                self.assertEqual(pedido.riscos(texto), esperado)

    def test_tarefa_comum_sem_risco(self):
        for texto in ("passe os números dos pedidos do PDF para a planilha", "move my notes to the right folder",
                      "pasa los pedidos del PDF a la hoja de cálculo", "organize a página de notas"):
            with self.subTest(texto):
                self.assertEqual(pedido.riscos(texto), [])

    def test_falta_dado(self):
        with self.assertRaises(ValueError):
            pedido.montar("x", [], "y")

    def test_dinheiro_sai_com_codigo_2(self):
        self.assertEqual(rodar("pedido", "pagar o boleto", "--app", "Chrome", "--pronto", "x")[0], 2)
        self.assertEqual(rodar("pedido", "organizar notas", "--app", "Notas", "--pronto", "x")[0], 0)


if __name__ == "__main__":
    unittest.main()
