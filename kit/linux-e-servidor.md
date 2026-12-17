# Linux e servidor sem monitor: o que vimos no teste real

Teste de 17/12/2026, com o Cua Driver 0.73.7 e o Antigravity CLI 1.5.30:

- **Linux ARM, Ubuntu 24.04, GNOME em X11 (área de trabalho remota):** o Antigravity calculou 12 × 12 = 144 clicando na Calculadora.
- **Servidor sem monitor, Ubuntu 26.04, x86_64, 2 GB:** com a tela virtual abaixo, calculou 9 × 8 = 72 clicando no xcalc.

## Instalar sem ligar a outros agentes e sem dados de uso

```bash
export CUA_DRIVER_NO_CONNECT=1 CUA_DRIVER_RS_TELEMETRY_ENABLED=false
/bin/bash -c "$(curl -fsSL https://cua.ai/driver/install.sh)"
cua-driver telemetry disable
cua-driver doctor
```

O `doctor` deve mostrar `[ok]` em "display server: X11" e em "AT-SPI". Num servidor sem monitor, isso só aparece depois de ligar a tela virtual (passo 4 abaixo).

## Quatro coisas que pegam no Linux

1. **Para usar `cua-driver call` no terminal, o serviço precisa estar rodando:** `cua-driver serve`. O Antigravity não precisa disso, porque abre o seu próprio pelo `cua-driver mcp`.
2. **Agir "sem mexer na tela" pede o `/dev/uinput`.** Sem ele, o Cua Driver recusa e indica `delivery_mode: "foreground"`. Nesse modo ele traz a janela para a frente, clica ou digita e devolve a janela que estava ativa. Funciona, mas a janela aparece por um instante.
3. **Antes de clicar, capture a janela** com `get_window_state`, usando o mesmo nome de `session` nas duas chamadas. O clique usa as posições dessa captura; sem ela vem o erro `screenshot_context_missing`.
4. **A leitura dos botões (acessibilidade) pode faltar.** No nosso teste, o endereço do serviço de acessibilidade da área remota tinha sido apagado. O Cua Driver passou a usar só a imagem e clicou por posição, e funcionou. Para recriar o endereço, saia da sessão gráfica e entre de novo. Apps antigos, como o xcalc, não têm acessibilidade e também vão pela imagem.

## Servidor sem monitor (VPS)

1. Instale os pacotes (Ubuntu):

   ```bash
   sudo apt-get install -y --no-install-recommends xvfb at-spi2-core x11-apps openbox dbus-x11 git
   ```

2. No seu usuário do servidor (não no root), instale o Cua Driver com o comando do começo.
3. Ainda no servidor, baixe o kit:

   ```bash
   git clone https://github.com/inematds/antigravity-usa-seu-pc && cd antigravity-usa-seu-pc
   ```

4. Ligue a tela virtual: `bash kit/tela-virtual.sh`. Confira com `. ~/.cache/cua-tela/env && cua-driver doctor`. Para desligar depois: `bash kit/tela-virtual.sh parar`.
5. O SSH precisa entrar sem pedir senha (com chave), porque o Antigravity conversa com o Cua Driver por ele. Teste no seu computador: `ssh voce@servidor true` deve voltar sem perguntar nada.
6. No seu computador, ligue o Antigravity ao Cua Driver do servidor por SSH:

   ```bash
   agy mcp add cua-servidor -- ssh voce@servidor ". ~/.cache/cua-tela/env; exec ~/.local/bin/cua-driver mcp"
   ```

   Essa ligação não tem o limite de nível do kit: o Antigravity pode usar todas as ferramentas na tela do servidor. Use só para teste e tire depois com `agy mcp remove cua-servidor`.

Coube num servidor de 2 GB que já rodava outros serviços. Desligue a tela virtual depois do teste para liberar memória.
