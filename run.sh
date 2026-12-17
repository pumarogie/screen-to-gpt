#!/bin/bash
set -eu
cd "$(dirname "$0")"
prompt=${1:-}
if [ -z "$prompt" ]; then
  read -r prompt || [ -n "$prompt" ]
fi
case "$prompt" in
  code-prompt|task-prompt) printf '%s\n' "$prompt" | ./venv/bin/python screen-to-gpt.py ;;
  *) echo "Choose code-prompt or task-prompt" >&2; exit 2 ;;
esac
