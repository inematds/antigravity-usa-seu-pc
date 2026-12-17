# PLAYBOOK — do zero ao Antigravity usando o seu computador com limite

## 1. Pastas

```
antigravity-usa-seu-pc/
├── controle/        # ligar.py (configuração), pedido.py (texto), __main__.py (comandos)
├── kit/             # pedidos prontos, segurança, qual escolher
├── tests/           # 12 testes, só biblioteca padrão
└── guia/            # página PT/EN/ES
```

## 2. Como as peças se ligam

```mermaid
flowchart LR
  V[Você: pedido e aprovação] --> A[Antigravity: decide]
  A -->|MCP, só as ferramentas do nível| C[Cua Driver: vê, clica, digita]
  C --> P[Apps do computador]
  P -->|tela| C --> A
```

## 3. A configuração

Arquivo `~/.gemini/config/mcp_config.json`. **Junte, nunca escreva por cima**: ele guarda todas as suas conexões.

```json
{"mcpServers": {"cua-driver": {"command": "/caminho/cua-driver", "args": ["mcp"],
  "enabledTools": ["list_apps", "list_windows", "get_window_state"]}}}
```

## 4. Pedido para a IA montar o código

```text
Crie um programa Python 3, só biblioteca padrão, com quatro comandos: ligar, desligar, checar e pedido.
ligar: lê o mcp_config.json, junta a entrada cua-driver preservando o resto, põe enabledTools conforme o nível
(olhar, ajudar, completo), só mostra por padrão e grava com --aplicar, com cópia de segurança e troca atômica.
JSON inválido: recusa sem tocar no arquivo. desligar: tira só essa entrada. checar: diz o que falta.
pedido: monta o texto com tarefa, apps, como saber que terminou e seis regras (plano antes, não pedir copiar e colar,
parar antes de enviar/apagar/pagar, não abrir banco nem senha, parar se a tela for outra, conferir no fim), em PT, EN e ES.
Escreva um teste para cada regra.
```

## 5. Testar, nesta ordem

1. `python3 -m unittest discover -s tests -t .` → `OK`
2. `python3 -m controle ligar --nivel olhar` → só mostra
3. com `--aplicar`, abra Customizations > Installed > MCP Servers no Antigravity e veja `cua-driver` conectado
4. nível olhar: peça a lista de janelas. Ele não deve ter como clicar
5. nível ajudar: peça um "Olá" no editor de texto e aprove cada cartão
6. `python3 -m controle desligar --aplicar` → a conexão some, as outras ficam

Os passos 3 a 6 dependem do Cua Driver instalado e não foram rodados por nós.

## 6. Agendar?

Não recomendamos: o controle da tela pede alguém olhando e aprovando.
