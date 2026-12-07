#!/bin/sh
# Installs the Forge built for this trial (M-AGENT-WEAK-FIXES, fresh questions), committed beside this
# script, whether the session's start or the MCP server asks first.
bin="$HOME/.local/bin/forge"
here=$(cd "$(dirname "$0")" && pwd)
if [ ! -x "$bin" ]; then
  mkdir -p "$HOME/.local/bin" && cp "$here/forge" "$bin.$$" && chmod +x "$bin.$$" && mv -f "$bin.$$" "$bin"
fi
[ -x "$bin" ] && ln -sf "$bin" /usr/local/bin/forge 2>/dev/null
exit 0
