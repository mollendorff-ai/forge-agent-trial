#!/bin/sh
# Installs the forge release binary committed beside this script, at the session's start.
bin="$HOME/.local/bin/forge"
here=$(cd "$(dirname "$0")" && pwd)
if [ ! -x "$bin" ]; then
  mkdir -p "$HOME/.local/bin" && cp "$here/forge" "$bin.$$" && chmod +x "$bin.$$" && mv -f "$bin.$$" "$bin"
fi
[ -x "$bin" ] && ln -sf "$bin" /usr/local/bin/forge 2>/dev/null
exit 0
