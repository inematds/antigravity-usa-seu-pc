# Antigravity uses your computer — a free kit from INEMA

[![Antigravity uses your computer](guia/assets/banner-en.jpg)](https://inematds.github.io/antigravity-usa-seu-pc/guia/en/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## What it is

Antigravity is Google’s AI agent app. With Cua Driver, an open-source program from another company, it can see your screen, open apps, click, and type for you. This free kit is for anyone tired of copying and pasting between AI and apps. It connects the two while preserving your existing connections, lets you choose how much the AI can do, and builds a prompt for your task. You need a computer with Python 3, Antigravity, and Cua Driver.

## 📖 User guide

Full guide **https://inematds.github.io/antigravity-usa-seu-pc/guia/en/**

Build from scratch with [PLAYBOOK.md](PLAYBOOK.md).

## Prompt to paste into your AI

```text
Read the repository at https://github.com/inematds/antigravity-usa-seu-pc, including the README and the kit folder. Explain in plain language what it does, what it doesn’t do, and what the risks are. Wait for my approval before installing or changing anything. Once I approve, check whether I have Python 3, Antigravity, and Cua Driver. If anything is missing, show me the installation instructions from the official site and wait for my approval. Download the kit into a folder of mine, run the tests, and show me that they passed. Then connect Antigravity and Cua Driver at the "olhar" (look only) level. Show me what will change before you make the change, and tell me how to restart the connection in Antigravity. Once I confirm it worked, switch to the "ajudar" (help with clicks and typing) level, remind me to restart the connection again, and give me a ready-to-use prompt for the first test: type "Hello" in the text editor.
```

## Explore without installing and find the download

- **Just want to understand how it works?** The [guide](https://inematds.github.io/antigravity-usa-seu-pc/guia/en/) explains how it works, its limits, and the risks.
- **Where can I download it?** The kit comes as a folder of Python files at https://github.com/inematds/antigravity-usa-seu-pc. It has no installer.

## The process from start to finish (8 steps)

🧠 = you · ⚙️ = kit script (no AI or internet required) · 🤖 = the AI working for you

| # | Step | Command / what happens | Who |
|---|---|---|---|
| 1 | Download the kit | `git clone https://github.com/inematds/antigravity-usa-seu-pc && cd antigravity-usa-seu-pc` | 🤖 |
| 2 | Run the tests | `python3 -m unittest discover -s tests -t .` → `Ran 12 tests … OK` | ⚙️ |
| 3 | Install Antigravity and Cua Driver | Official pages at https://antigravity.google/download and https://cua.ai/docs/cua-driver/quickstart | 🧠 |
| 4 | Check what’s missing | `python3 -m controle checar` | ⚙️ |
| 5 | Connect with limited access | `python3 -m controle ligar --nivel olhar` previews the change. Add `--aplicar` to save the change and keep a backup. | ⚙️ |
| 6 | Build the prompt | `python3 -m controle pedido "copy the orders from the PDF to the spreadsheet" --app Excel --app "PDF reader" --pronto "the total matches the PDF" --lingua en` | ⚙️ |
| 7 | Use it | Paste the prompt into Antigravity and approve each card. | 🧠 + 🤖 |
| 8 | Disconnect anytime | `python3 -m controle desligar --aplicar` | ⚙️ |

---

## Technical setup

### Prerequisites

- Python 3 (tested with 3.12 on Linux on December 16, 2026). The kit uses only the standard library. On Windows, replace `python3` with `py`.
- Cua Driver runs on macOS 14+, Windows 10/11, or 64-bit Linux with a desktop environment.
- Antigravity. The free plan includes Gemini 4 Hydrogen with a weekly quota.

### Install Cua Driver (commands from the official page)

```bash
/bin/bash -c "$(curl -fsSL https://cua.ai/driver/install.sh)"   # macOS and Linux
irm https://cua.ai/driver/install.ps1 | iex                       # Windows (PowerShell)
cua-driver permissions grant                                      # macOS only: grants both permissions
cua-driver doctor                                                 # checks the installation
```

**Important** — This installer also connects Cua Driver to Claude Code, Codex, and Cursor if you have them installed. Those connections have unrestricted access to Cua Driver. To skip those connections on macOS and Linux, run `export CUA_DRIVER_NO_CONNECT=1` before installing. The program sends usage data without sending content. Run `cua-driver telemetry disable` to turn off telemetry.

### Levels

| Level | What the AI can do |
|---|---|
| `olhar` (view only, default) | List apps and windows, view the screen, and inspect what’s visible |
| `ajudar` (help) | Everything in `olhar`, plus open apps, use menus, click, scroll, and type |
| `completo` (full access) | Use all Cua Driver tools |

The `ajudar` level excludes dedicated tools for force-quitting apps, accessing the clipboard, and connecting to browsers. **This is not a barrier.** The AI can still use clicks, menus, and keyboard input to interact with anything that’s open, including closing apps, copying content, and using a browser where you’re already signed in. Approval cards are what keep those actions in check.

The kit sets the limit through Antigravity’s `enabledTools` field in the `cua-driver` entry in `~/.gemini/config/mcp_config.json`. To move up a level, run `ligar` again with a different `--nivel` value.

### Files

| File | Purpose |
|---|---|
| [`controle/ligar.py`](controle/ligar.py) | Adds or removes the connection and saves the configuration with a backup |
| [`controle/pedido.py`](controle/pedido.py) | Builds the prompt (PT, EN, ES) and flags actions involving money, passwords, deletion, or sending |
| [`kit/pedidos-prontos.md`](kit/pedidos-prontos.md) | Six prompts to copy |
| [`kit/seguranca.md`](kit/seguranca.md) | Precautions and gaps in the tool restrictions |
| [`kit/qual-escolher.md`](kit/qual-escolher.md) | How to choose between this kit and Skydive |

### Test coverage and verification

The 12 tests cover preview mode leaving files untouched, preservation of other connections, backup creation, repeat runs, all three levels, leaving malformed files untouched, disconnection, prompt wording in all three languages, risk detection in all three languages, ordinary tasks running without alerts, missing input, and exit codes. Antigravity CLI 1.5.30 read the generated configuration on December 16, 2026. **Testing stopped at configuration validation.** Running the kit with Cua Driver installed and checking the limits during live AI use are still unverified.

## Official sources

[Antigravity MCP documentation](https://antigravity.google/docs/mcp) · [Permissions](https://antigravity.google/docs/permissions) · [Plans](https://antigravity.google/pricing) · [Cua Driver](https://github.com/trycua/cua) · [Quickstart](https://cua.ai/docs/cua-driver/quickstart)

This is an unofficial kit from INEMA. Free at https://inema.club · MIT License.