#!/bin/bash
# Tela virtual para o Cua Driver num servidor sem monitor (Linux, X11).
# Precisa de: xvfb at-spi2-core openbox dbus-x11 (veja kit/linux-e-servidor.md).
# Uso:   bash kit/tela-virtual.sh          sobe a tela :55 e o Cua Driver
#        bash kit/tela-virtual.sh parar    desliga tudo o que subiu
# Depois: . ~/.cache/cua-tela/env  (para usar `cua-driver call ...` no terminal)
set -u
D="${CUA_TELA:-:55}"
DIR="$HOME/.cache/cua-tela"
mkdir -p "$DIR" || { echo "não consegui criar $DIR (confira o dono de ~/.cache)"; exit 1; }
CUA="$HOME/.local/bin/cua-driver"

if [[ "${1:-}" == "parar" ]]; then
  "$CUA" stop >/dev/null 2>&1
  [[ -f "$DIR/pids" ]] && kill $(cat "$DIR/pids") 2>/dev/null
  rm -f "$DIR/pids" "$DIR/env"
  echo "tela $D desligada"; exit 0
fi

[[ -f "$DIR/pids" ]] && { echo "já está ligada ($DIR/pids); use: bash $0 parar"; exit 1; }

Xvfb "$D" -screen 0 1280x800x24 -nolisten tcp >"$DIR/xvfb.log" 2>&1 & XP=$!; echo $XP >"$DIR/pids"
sleep 1
kill -0 $XP 2>/dev/null || { echo "a tela $D não subiu (ocupada?); veja $DIR/xvfb.log ou use CUA_TELA=:56"; rm -f "$DIR/pids"; exit 1; }
export DISPLAY="$D"
eval "$(dbus-launch --sh-syntax)"; echo "$DBUS_SESSION_BUS_PID" >>"$DIR/pids"
/usr/libexec/at-spi-bus-launcher --launch-immediately >"$DIR/atspi.log" 2>&1 & echo $! >>"$DIR/pids"
sleep 1
/usr/libexec/at-spi2-registryd >>"$DIR/atspi.log" 2>&1 & echo $! >>"$DIR/pids"
openbox >"$DIR/openbox.log" 2>&1 & echo $! >>"$DIR/pids"
sleep 1
printf 'export DISPLAY=%s\nexport DBUS_SESSION_BUS_ADDRESS=%q\n' "$D" "$DBUS_SESSION_BUS_ADDRESS" >"$DIR/env"
nohup "$CUA" serve >"$DIR/serve.log" 2>&1 & echo $! >>"$DIR/pids"
sleep 3
echo "tela $D ligada. Confira: . $DIR/env && cua-driver doctor"
