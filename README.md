# Antigravity usa o seu computador — kit grátis do INEMA

[![Antigravity usa o seu computador](guia/assets/banner.jpg)](https://inematds.github.io/antigravity-usa-seu-pc/guia/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## O que é

O Antigravity é o app de agentes de IA do Google. Com o Cua Driver, um programa de código aberto de outra empresa, ele passa a ver a sua tela, abrir apps, clicar e digitar por você. Este kit gratuito é para quem está cansado de copiar e colar entre a IA e os apps. Ele liga as duas peças sem apagar as conexões que você já tem, deixa você escolher quanto a IA pode fazer e monta o pedido certo. Você precisa de um computador com Python 3, do Antigravity e do Cua Driver.

## 📖 Guia de uso

Guia completo: **https://inematds.github.io/antigravity-usa-seu-pc/guia/**

🎬 Vídeo: [passo a passo para iniciantes (2 min)](https://www.youtube.com/watch?v=vSvRIBK4vVM)

Construir do zero: [PLAYBOOK.md](PLAYBOOK.md)

## Pedido para colar na sua IA

```text
Leia o repositório https://github.com/inematds/antigravity-usa-seu-pc (o README e a pasta kit). Me explique em linguagem simples o que ele faz, o que ele não faz e os riscos. Não instale nem mude nada antes do meu sim. Com o meu sim: veja se eu tenho o Python 3, o Antigravity e o Cua Driver; se faltar algum, me mostre como a página oficial manda instalar e espere o meu sim. Baixe o kit numa pasta minha, rode os testes e me mostre que passaram. Depois ligue os dois no nível "olhar", mostrando antes o que vai mudar, e me diga como reiniciar a conexão no Antigravity. Quando eu confirmar que funcionou, passe para o nível "ajudar", me lembre de reiniciar a conexão de novo e me dê o pedido pronto do primeiro teste: escrever "Olá" no editor de texto.
```

## Usar sem instalar e onde baixar

- **Quer só entender?** O [guia](https://inematds.github.io/antigravity-usa-seu-pc/guia/) mostra como funciona, os limites e os riscos.
- **Onde baixar?** Não há instalador do kit: é uma pasta de arquivos Python em https://github.com/inematds/antigravity-usa-seu-pc

## O processo, do início ao fim (8 passos)

🧠 = você · ⚙️ = script do kit (sem IA, sem internet) · 🤖 = a IA trabalhando por você

| # | Passo | Comando / o que acontece | Quem |
|---|---|---|---|
| 1 | Baixar o kit | `git clone https://github.com/inematds/antigravity-usa-seu-pc && cd antigravity-usa-seu-pc` | 🤖 |
| 2 | Testar | `python3 -m unittest discover -s tests -t .` → `Ran 12 tests … OK` | ⚙️ |
| 3 | Instalar o Antigravity e o Cua Driver | páginas oficiais: https://antigravity.google/download e https://cua.ai/docs/cua-driver/quickstart | 🧠 |
| 4 | Ver o que falta | `python3 -m controle checar` | ⚙️ |
| 5 | Ligar com limite | `python3 -m controle ligar --nivel olhar` mostra; com `--aplicar`, grava e guarda cópia | ⚙️ |
| 6 | Montar o pedido | `python3 -m controle pedido "passar os pedidos do PDF para a planilha" --app Excel --app "Leitor de PDF" --pronto "o total bate com o PDF"` | ⚙️ |
| 7 | Usar | cola o pedido no Antigravity e aprova cada cartão | 🧠 + 🤖 |
| 8 | Desligar quando quiser | `python3 -m controle desligar --aplicar` | ⚙️ |

---

## Instalação técnica

### Pré-requisitos

- Python 3 (testado com 3.12 em Linux, 16/12/2026). Só biblioteca padrão. No Windows, troque `python3` por `py`.
- Cua Driver: macOS 14+, Windows 10/11 ou Linux de 64 bits com área de trabalho.
- Antigravity. O plano de zero dólar traz o Gemini 4 Hydrogen com cota semanal.

### Instalar o Cua Driver (comandos da página oficial)

```bash
/bin/bash -c "$(curl -fsSL https://cua.ai/driver/install.sh)"   # macOS e Linux
irm https://cua.ai/driver/install.ps1 | iex                       # Windows (PowerShell)
cua-driver permissions grant                                      # só macOS: as duas permissões
cua-driver doctor                                                 # confere a instalação
```

**Atenção:** esse instalador também liga o Cua Driver ao Claude Code, ao Codex e ao Cursor, se você os tiver, sem o limite deste kit. Para evitar, rode antes `export CUA_DRIVER_NO_CONNECT=1` (macOS e Linux) ou `$env:CUA_DRIVER_NO_CONNECT=1` (Windows, no mesmo PowerShell). O programa envia dados de uso sem conteúdo; `cua-driver telemetry disable` desliga. No Windows, segundo o instalador, a instalação é toda automática, não pede administrador e cria uma tarefa que liga o Cua Driver quando você entra no Windows.

### Níveis

| Nível | O que a IA enxerga |
|---|---|
| `olhar` (padrão) | listar apps e janelas, ver a tela, conferir |
| `ajudar` | o anterior + abrir app, menu, clicar, rolar e digitar |
| `completo` | todas as ferramentas do Cua Driver |

No `ajudar`, ficam de fora as ferramentas próprias de encerrar app à força, área de transferência e conexão ao navegador. **Não é uma barreira:** com clique, menu e teclado a IA ainda alcança o que está aberto, inclusive fechar, copiar e usar um navegador logado. Quem segura isso é o cartão de aprovação.

O limite usa o campo `enabledTools` do Antigravity, na entrada `cua-driver` de `~/.gemini/config/mcp_config.json`. Para subir de nível, rode `ligar` de novo com outro `--nivel`.

### Arquivos

| Arquivo | Para quê |
|---|---|
| [`controle/ligar.py`](controle/ligar.py) | junta, retira e grava com cópia de segurança |
| [`controle/pedido.py`](controle/pedido.py) | monta o pedido (PT, EN, ES) e aponta dinheiro, senha, apagar e enviar |
| [`kit/pedidos-prontos.md`](kit/pedidos-prontos.md) | seis pedidos para copiar |
| [`kit/seguranca.md`](kit/seguranca.md) | cuidados e o que o limite não cobre |
| [`kit/qual-escolher.md`](kit/qual-escolher.md) | este caminho ou o Skydive |
| [`kit/linux-e-servidor.md`](kit/linux-e-servidor.md) | Linux e servidor sem monitor: o que vimos no teste real |
| [`kit/tela-virtual.sh`](kit/tela-virtual.sh) | liga uma tela virtual num servidor para o Cua Driver |

### O que foi testado e o que não foi

Os 12 testes cobrem: só mostrar não grava; outras conexões preservadas; cópia de segurança; rodar duas vezes; os três níveis; arquivo quebrado não é tocado; desligar; a frase do pedido nas três línguas; riscos nas três línguas; tarefa comum sem alarme; dado faltando; código de saída. O Antigravity CLI 1.5.30 leu a configuração gerada em 16/12/2026.

**Teste real em 17/12/2026, com o Cua Driver 0.73.7:**

- **Linux ARM (Ubuntu 24.04, GNOME em X11, área de trabalho remota):** o kit ligou no nível "ajudar". A pedido em português, o Antigravity CLI achou a Calculadora, clicou C, 1, 2, ×, 1, 2 e = e leu 144 no visor. Conferimos com uma captura nossa.
- **Servidor sem monitor (Ubuntu 26.04, x86_64, 2 GB):** com a tela virtual do [`kit/tela-virtual.sh`](kit/tela-virtual.sh), o Antigravity rodando em outro computador, ligado por SSH ao Cua Driver do servidor, calculou 9 × 8 = 72 no xcalc.

O que aprendemos no teste está em [`kit/linux-e-servidor.md`](kit/linux-e-servidor.md). **Não testamos** no macOS nem no Windows, nem no app do Antigravity (só no CLI). Também não testamos se o limite recusa uma ferramenta fora do nível com a IA em uso.

## Fontes oficiais

[Antigravity: MCP](https://antigravity.google/docs/mcp) · [permissões](https://antigravity.google/docs/permissions) · [planos](https://antigravity.google/pricing) · [Cua Driver](https://github.com/trycua/cua) · [início rápido](https://cua.ai/docs/cua-driver/quickstart)

O kit não é oficial do Google nem da Cua. Grátis em https://inema.club · Licença MIT.
