#!/bin/sh
set -e

PORT="${PORT:-8000}"
echo "Starting UI Navigator backend on 0.0.0.0:${PORT}"
echo "Working directory: $(pwd)"

python -c "import ui_navigator_agent; import main; print('imports ok')"

exec uvicorn main:app --host 0.0.0.0 --port "${PORT}"
