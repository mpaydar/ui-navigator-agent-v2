#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$(dirname "$0")"

# Use the project venv, not system/conda Python
source "$ROOT/.venv/bin/activate"

# Install agent + backend deps if missing
pip install -q -e "$ROOT"
pip install -q -r requirements.txt

exec uvicorn main:app --reload --host 127.0.0.1 --port 8000
