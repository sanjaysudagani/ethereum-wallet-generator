#!/usr/bin/env bash
set -euo pipefail

if ! command -v python3 >/dev/null 2>&1; then
  echo "python3 is not installed. Install Python 3.10+ and try again."
  exit 1
fi

if [ ! -d ".venv" ]; then
  python3 -m venv .venv
fi

VENV_PYTHON=".venv/bin/python"
if [ ! -x "$VENV_PYTHON" ]; then
  echo "Virtual environment setup failed. Please install Python venv support and try again."
  exit 1
fi

".venv/bin/pip3" install -r requirements.txt
exec "$VENV_PYTHON" wallet_generator.py "$@"
