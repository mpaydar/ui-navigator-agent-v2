FROM python:3.12-slim

WORKDIR /app

COPY dist/ui_navigator_agent-0.1.0-py3-none-any.whl .
COPY ui-navigator-backend/requirements.txt .

RUN pip install --no-cache-dir ui_navigator_agent-0.1.0-py3-none-any.whl \
    && pip install --no-cache-dir -r requirements.txt \
    && playwright install --with-deps chromium

COPY ui-navigator-backend/main.py .

ENV AGENT_HEADLESS=true

EXPOSE 8000
CMD ["sh", "-c", "exec uvicorn main:app --host 0.0.0.0 --port ${PORT:-8000}"]
