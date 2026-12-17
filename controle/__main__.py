"""python3 -m controle ligar|desligar|checar|pedido"""
import argparse
import json
import platform
import sys

from . import ligar, pedido


def main(argv=None):
    p = argparse.ArgumentParser(prog="controle", description="Antigravity usando o seu computador, com limite.")
    s = p.add_subparsers(dest="acao", required=True)
    a = s.add_parser("ligar", help="junta o Cua Driver ao Antigravity")
    a.add_argument("--nivel", choices=ligar.NIVEIS, default="olhar")
    a.add_argument("--driver", help="caminho do cua-driver, se não for achado")
    d = s.add_parser("desligar", help="tira o Cua Driver do Antigravity")
    c = s.add_parser("checar", help="diz o que já está pronto e o que falta")
    for x in (a, d, c):
        x.add_argument("--config", default=str(ligar.CONFIG))
    for x in (a, d):
        x.add_argument("--aplicar", action="store_true", help="grava (sem isso, só mostra)")
    q = s.add_parser("pedido", help="monta o pedido e aponta os riscos")
    q.add_argument("tarefa")
    q.add_argument("--app", action="append", required=True)
    q.add_argument("--pronto", required=True, help="como saber que terminou")
    q.add_argument("--lingua", choices=pedido.TEXTO, default="pt")
    o = p.parse_args(argv)

    if o.acao == "pedido":
        print(pedido.montar(o.tarefa, o.app, o.pronto, o.lingua))
        achados = pedido.riscos(o.tarefa)
        print("\n--- Conferência (não vai no pedido) ---")
        for r in achados:
            print(f"ATENÇÃO, {r}: {pedido.CONSELHO[r]}")
        if not achados:
            print("Nenhuma palavra de risco achada. Leia o pedido mesmo assim.")
        return 2 if {"dinheiro", "senha"} & set(achados) else 0

    try:
        dados = ligar.ler(o.config)
    except ligar.ConfigInvalida as e:
        print(f"ERRO: {e}")
        return 1

    if o.acao == "checar":
        driver, nivel = ligar.achar_driver(), ligar.nivel_atual(dados)
        print(f"Sistema: {platform.system()} {platform.machine()}")
        print(f"Cua Driver: {driver or 'FALTA instalar'}")
        outros = [n for n in dados.get("mcpServers", {}) if n != ligar.NOME]
        print(f"Ligado ao Antigravity: {'sim, nível ' + nivel if nivel else 'FALTA ligar'}")
        print(f"Outras conexões preservadas: {', '.join(outros) or 'nenhuma'}")
        return 0 if driver and nivel else 1

    if o.acao == "desligar":
        novo = ligar.retirar(dados)
    else:
        driver = o.driver or ligar.achar_driver()
        if not driver:
            print("ERRO: não achei o cua-driver. Instale primeiro ou passe --driver <caminho>.")
            return 1
        novo = ligar.juntar(dados, driver, o.nivel)
        print(f"Nível {o.nivel}: {ligar.NIVEIS[o.nivel][1]}")
    if novo == dados:
        print("Nada a mudar.")
        return 0
    print(json.dumps({ligar.NOME: novo.get("mcpServers", {}).get(ligar.NOME, "(retirado)")}, ensure_ascii=False, indent=2))
    if not o.aplicar:
        print("Só mostrei. Para gravar, repita com --aplicar.")
        return 0
    copia = ligar.gravar(o.config, novo)
    print(f"Gravado em {o.config}. Cópia de segurança: {copia or 'não havia arquivo antes'}")
    print("Reinicie a conexão na tela Customizations > Installed > MCP Servers do Antigravity.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
