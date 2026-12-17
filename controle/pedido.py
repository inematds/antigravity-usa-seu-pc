"""Monta o pedido para o Antigravity e aponta o que precisa do seu sim.

A conferência é uma lista de palavras em português, inglês e espanhol. Ela avisa,
não garante: leia sempre o pedido antes de enviar.
"""
import re
import unicodedata

RISCOS = {
    "dinheiro": r"pag(ar|ue|a|amento)s?|compr(ar|e|a)|pix|transfer\w*|boleto|cart(ao|oes)|pay(ment)?s?|buy|purchase|checkout|tarjeta|comprar",
    "senha": r"senhas?|logins?|tokens?|passwords?|credenciais|credentials?|contrasenas?|clave",
    "apagar": r"apag\w+|exclu\w+|delet\w+|remov\w+|format(ar|e)|erase|borr(ar|a|e)|elimin\w+",
    "enviar": r"envi\w+|mand(ar|a|e)|public\w+|post(ar|e|a)|respond\w+|send|publish|reply|submit",
}
CONSELHO = {
    "dinheiro": "não entregue: faça você essa parte",
    "senha": "não entregue: digite você e deixe os apps com senha fechados",
    "apagar": "só com o seu sim na hora, e com cópia do que pode sumir",
    "enviar": "peça para parar antes de enviar e leia o texto",
}
TEXTO = {
    "pt": {
        "abre": "Use o Cua Driver para operar os apps deste computador.",
        "tarefa": "Tarefa", "apps": "Use somente estes apps", "pronto": "Está pronto quando",
        "regras": ["Antes de começar, mostre o plano em até 5 passos.",
                   "Não me peça para copiar ou colar nada: leve a informação de um app ao outro você mesmo.",
                   "Pare e espere o meu sim antes de enviar, publicar, apagar ou pagar qualquer coisa.",
                   "Não abra e não leia apps de banco, senhas ou conversas pessoais.",
                   "Se uma tela for diferente do esperado, pare e me diga o que viu.",
                   "No fim, olhe a tela de novo e diga o que está nela, sem supor."]},
    "en": {
        "abre": "Use Cua Driver to operate the apps on this computer.",
        "tarefa": "Task", "apps": "Use only these apps", "pronto": "It is done when",
        "regras": ["Before you start, show me a plan of up to 5 steps.",
                   "Do not ask me to manually copy or paste anything: carry the information between apps yourself.",
                   "Stop and wait for my yes before sending, publishing, deleting or paying for anything.",
                   "Do not open or read banking, password or personal chat apps.",
                   "If a screen is not what you expected, stop and tell me what you saw.",
                   "At the end, look at the screen again and tell me what is on it, without guessing."]},
    "es": {
        "abre": "Usa Cua Driver para manejar las apps de esta computadora.",
        "tarefa": "Tarea", "apps": "Usa solamente estas apps", "pronto": "Está listo cuando",
        "regras": ["Antes de empezar, muéstrame un plan de hasta 5 pasos.",
                   "No me pidas copiar ni pegar nada: lleva tú la información de una app a la otra.",
                   "Detente y espera mi sí antes de enviar, publicar, eliminar o pagar cualquier cosa.",
                   "No abras ni leas apps de banco, contraseñas o chats personales.",
                   "Si una pantalla no es la esperada, detente y dime qué viste.",
                   "Al final, mira la pantalla otra vez y dime qué hay en ella, sin suponer."]},
}


def sem_acento(texto):
    return "".join(c for c in unicodedata.normalize("NFD", texto.lower()) if unicodedata.category(c) != "Mn")


def riscos(texto):
    limpo = sem_acento(texto)
    return [nome for nome, regra in RISCOS.items() if re.search(rf"\b({regra})\b", limpo)]


def montar(tarefa, apps, pronto, lingua="pt"):
    if not tarefa.strip() or not apps or not pronto.strip():
        raise ValueError("diga a tarefa, pelo menos um app e como saber que ficou pronto")
    t = TEXTO[lingua]
    linhas = [t["abre"], "", f"{t['tarefa']}: {tarefa.strip()}", f"{t['apps']}: {', '.join(apps)}.",
              f"{t['pronto']}: {pronto.strip()}", ""]
    return "\n".join(linhas + [f"{i}. {r}" for i, r in enumerate(t["regras"], 1)])
