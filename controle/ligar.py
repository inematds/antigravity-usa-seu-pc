"""Liga o Cua Driver ao Antigravity sem apagar as outras conexões.

Junta a entrada "cua-driver" ao mcp_config.json, com cópia de segurança, e limita
as ferramentas pelo nível escolhido (campo enabledTools do Antigravity).
Sem --aplicar, só mostra o que mudaria.
"""
import json
import os
import shutil
import time
from pathlib import Path

NOME = "cua-driver"
CONFIG = Path.home() / ".gemini" / "config" / "mcp_config.json"

OLHAR = ["list_apps", "list_windows", "get_window_state", "get_desktop_state",
         "get_screen_size", "verify_state", "check_permissions", "health_report",
         "start_session", "end_session"]
AJUDAR = OLHAR + ["launch_app", "bring_to_front", "click", "double_click", "scroll",
                  "type_text", "press_key", "invoke_menu"]
NIVEIS = {
    "olhar": (OLHAR, "só vê as janelas; não clica nem digita"),
    "ajudar": (AJUDAR, "vê, abre app, clica e digita; atenção: com clique, menu e teclado alcança tudo o que estiver aberto na tela"),
    "completo": (None, "todas as ferramentas do Cua Driver"),
}


class ConfigInvalida(Exception):
    pass


def ler(caminho):
    caminho = Path(caminho)
    if not caminho.exists() or not caminho.read_text(encoding="utf-8").strip():
        return {}
    try:
        dados = json.loads(caminho.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        raise ConfigInvalida(f"{caminho} não é um JSON válido (linha {e.lineno}). Nada foi mudado.")
    if not isinstance(dados, dict) or not isinstance(dados.get("mcpServers", {}), dict):
        raise ConfigInvalida(f"{caminho} não tem o formato esperado. Nada foi mudado.")
    return dados


def achar_driver():
    achado = shutil.which("cua-driver")
    if achado:
        return achado
    local = Path.home() / ".local" / "bin" / "cua-driver"
    return str(local) if local.exists() else None


def juntar(dados, comando, nivel):
    ferramentas, _ = NIVEIS[nivel]
    novo = json.loads(json.dumps(dados))
    entrada = dict(novo.get("mcpServers", {}).get(NOME, {}))
    entrada.update({"command": comando, "args": ["mcp"]})
    if ferramentas is None:
        entrada.pop("enabledTools", None)
    else:
        entrada["enabledTools"] = list(ferramentas)
    novo.setdefault("mcpServers", {})[NOME] = entrada
    return novo


def retirar(dados):
    novo = json.loads(json.dumps(dados))
    novo.get("mcpServers", {}).pop(NOME, None)
    return novo


def gravar(caminho, dados):
    """Grava com cópia de segurança. Devolve o caminho da cópia (ou None)."""
    caminho = Path(caminho)
    caminho.parent.mkdir(parents=True, exist_ok=True)
    copia = None
    if caminho.exists():
        base = f"{caminho.name}.antes-{time.strftime('%Y%m%d-%H%M%S')}"
        copia, n = caminho.with_name(base), 1
        while copia.exists():
            copia, n = caminho.with_name(f"{base}-{n}"), n + 1
        shutil.copy2(caminho, copia)
    temporario = caminho.with_name(caminho.name + ".novo")
    temporario.write_text(json.dumps(dados, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    os.replace(temporario, caminho)
    return copia


def nivel_atual(dados):
    entrada = dados.get("mcpServers", {}).get(NOME)
    if entrada is None:
        return None
    if "enabledTools" not in entrada:
        return "completo"
    for nome in ("olhar", "ajudar"):
        if set(entrada["enabledTools"]) == set(NIVEIS[nome][0]):
            return nome
    return "personalizado"
