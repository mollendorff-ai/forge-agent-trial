#!/bin/sh
# Installs Forge 10.0.0-rc.39 (the release before F-MCP-WHEN) once, whether the session's start or the MCP server asks first.
bin="$HOME/.local/bin/forge"
if [ ! -x "$bin" ] && mkdir /tmp/forge-install.lock 2>/dev/null; then
  (cd /tmp && curl -fsSLo forge-install.sh https://raw.githubusercontent.com/mollendorff-ai/forge/main/install.sh \
    && FORGE_VERSION=v10.0.0-rc.39 sh forge-install.sh >/tmp/forge-install.log 2>&1)
  touch /tmp/forge-install.done
fi
i=0
while [ ! -x "$bin" ] && [ ! -e /tmp/forge-install.done ] && [ $i -lt 120 ]; do sleep 1; i=$((i+1)); done
[ -x "$bin" ] && ln -sf "$bin" /usr/local/bin/forge 2>/dev/null
exit 0
