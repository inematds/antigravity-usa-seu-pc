# Antigravity uses your computer — a free kit from INEMA

[![Antigravity uses your computer](guia/assets/banner-en.jpg)](https://inematds.github.io/antigravity-usa-seu-pc/guia/en/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## What it is

Antigravity is Google’s AI agent app. With Cua Driver, an open-source program from another company, it can see your screen, open apps, click, and type for you. This free kit is for anyone tired of copying and pasting between AI and apps. It connects the two while preserving your existing connections, lets you choose how much the AI can do, and builds a prompt for your task. You need a computer with Python 3, Antigravity, and Cua Driver.

## 📖 User guide

Full guide **https://inematds.github.io/antigravity-usa-seu-pc/guia/en/**

🎬 Video: [stop copying and pasting between AI and your apps, in Portuguese (1 min 42 s)](https://www.youtube.com/watch?v=4bJlBRUOnq4) · [step by step for beginners, in Portuguese (2 min)](https://www.youtube.com/watch?v=vSvRIBK4vVM) · [what to limit before giving an AI your mouse and keyboard, in Portuguese (1 min 42 s)](https://www.youtube.com/watch?v=Sex-frcq6MQ)

Build from scratch with [PLAYBOOK.md](PLAYBOOK.md).

## Prompt to paste into your AI

```text
Read the repository at https://github.com/inematds/antigravity-usa-seu-pc, including the README and the kit folder. Explain in plain language what it does, what it doesn’t do, and what the risks are. Wait for my approval before installing or changing anything. Once I approve, check whether I have Python 3, Antigravity, and Cua Driver. If anything is missing, show me the installation instructions from the official site and wait for my approval. Download the kit into a folder of mine, run the tests, and show me that they passed. Then connect Antigravity and Cua Driver at the "olhar" (look only) level. Show me what will change before you make the change, and tell me how to restart the connection in Antigravity. Once I confirm it worked, switch to the "ajudar" (help with clicks and typing) level, remind me to restart the connection again, and give me a ready-to-use prompt for the first test: type "Hello" in the text editor.
```

## Explore without installing and find the download

- **Just want to understand how it works?** The [guide](https://inematds.github.io/antigravity-usa-seu-pc/guia/en/) explains how it works, its limits, and the risks.
- **Where can I download it?** The kit comes as a folder of Python files at https://github.com/inematds/antigravity-usa-seu-pc. It has no installer.

## How much it costs

The guide, the kit, and Cua Driver are free. Antigravity has a zero-dollar plan with a weekly quota and paid plans with more model options (checked on December 16, 2026). Check the pricing on the official site. The kit doesn't charge for usage.

- **🧠 AI:** Antigravity reads the screen, plans, clicks, and types. Each task uses up your plan's quota. If another AI installs the kit for you, it uses that AI's limit.
- **⚙️ Software, no AI:** The kit's commands check, connect, disconnect, and build the prompt on your computer, with no AI involved. Cua Driver only carries out the clicks the AI tells it to make.

## What’s in the kit

This kit helps you use Antigravity to work in the apps on your computer at the access level you choose. It also builds prompts that tell the AI to wait for your approval before it sends, publishes, deletes, or pays for anything. Here’s what you get:

**Main components**

- **[Connection with three access levels](controle/ligar.py)**: connects Cua Driver to Antigravity at the View, Help, or Full Access level. It shows you what will change and backs up your settings when you save.
- **[Check and disconnect](controle/__main__.py)**: checks whether Cua Driver is installed and connected, and shows the current access level. It can also disconnect Cua Driver while keeping your other connections intact.
- **[Prompt builder](controle/pedido.py)**: builds a prompt in one of three languages with your task, the apps the AI can use, and six rules. It flags words related to money, passwords, deleting, or sending.
- **[Six ready-to-use prompts (in Portuguese)](kit/pedidos-prontos.md)**: gives you prompts to copy for running your first test, viewing the screen, moving data from a PDF to a spreadsheet, filling out a registration form, handing a task off to another AI, and stopping everything.
- **[Safety checklist (in Portuguese)](kit/seguranca.md)**: explains what to close before you start, how to respond to approval requests, and what the kit’s access limits don’t cover.

**What else is included**

- **[Comparison with Skydive (in Portuguese)](kit/qual-escolher.md)**: compares the two options by computer requirements, subscription plans, how you write prompts, and setup. It also explains when to skip both.
- **[Linux and server setup guide (in Portuguese)](kit/linux-e-servidor.md)**: reports what we saw in testing and walks you through setup on Linux, including on a server without a monitor. It also covers common errors.
- **[Virtual display for servers](kit/tela-virtual.sh)**: starts a virtual display on a Linux server without a monitor and runs Cua Driver on it. It can also shut both down when you’re done.
- **[Playbook (in Portuguese)](PLAYBOOK.md)**: shows you how to rebuild the kit from scratch, with a folder structure, a connection diagram, a prompt for the AI to write the code, and the order to run the tests.
- **[12 automated tests](tests/test_controle.py)**: verify that the program keeps your existing connections intact, backs up your settings, respects the access levels, and flags potential risks in your prompt.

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

**Caution:** This installer also connects Cua Driver to Claude Code, Codex, and Cursor if you have them installed, without this kit’s restriction. To prevent this, first run `export CUA_DRIVER_NO_CONNECT=1` (macOS and Linux) or `$env:CUA_DRIVER_NO_CONNECT=1` (Windows, in the same PowerShell session). The program sends usage data without including content. Run `cua-driver telemetry disable` to turn it off. According to the installer, on Windows the installation is fully automatic, requires no administrator privileges, and creates a task that starts Cua Driver when you sign in to Windows.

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
| [`kit/linux-e-servidor.md`](kit/linux-e-servidor.md) | Linux and headless servers: what we observed in the real-world test |
| [`kit/tela-virtual.sh`](kit/tela-virtual.sh) | Starts a virtual display on a server for Cua Driver |

### Test coverage and verification

The 12 tests cover preview mode leaving files untouched, preservation of other connections, backup creation, repeat runs, all three levels, leaving malformed files untouched, disconnection, prompt wording in all three languages, risk detection in all three languages, ordinary tasks running without alerts, missing input, and exit codes. Antigravity CLI 1.5.30 read the generated configuration on December 16, 2026.

**Real-world test on December 17, 2026, with Cua Driver 0.73.7:**

- **ARM Linux (Ubuntu 24.04, GNOME on X11, remote desktop):** The kit was set to the "ajudar" level. In response to a request in Portuguese, Antigravity CLI found Calculator, clicked C, 1, 2, ×, 1, 2, and =, and read 144 from the display. We verified it with a screenshot we took ourselves.
- **Headless server (Ubuntu 26.04, x86_64, 2 GB):** Using the virtual display provided by [`kit/tela-virtual.sh`](kit/tela-virtual.sh), Antigravity running on another computer connected over SSH to Cua Driver on the server and calculated 9 × 8 = 72 in xcalc.

See [`kit/linux-e-servidor.md`](kit/linux-e-servidor.md) for what we learned. **We did not test** on macOS or Windows. We tested the Antigravity CLI only. We also did not test whether the restriction blocks a tool outside the selected level while the AI is in use.

## Official sources

[Antigravity MCP documentation](https://antigravity.google/docs/mcp) · [Permissions](https://antigravity.google/docs/permissions) · [Plans](https://antigravity.google/pricing) · [Cua Driver](https://github.com/trycua/cua) · [Quickstart](https://cua.ai/docs/cua-driver/quickstart)

This is an unofficial kit from INEMA. Free at https://inema.club · MIT License.