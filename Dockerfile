FROM python:3.12-slim

WORKDIR /app

COPY pyproject.toml requirements.txt ./
COPY src ./src
COPY ui-navigator-backend/main.py ./ui-navigator-backend/main.py
COPY scripts/railway-start.sh ./scripts/railway-start.sh

RUN chmod +x ./scripts/railway-start.sh \
    && pip install --no-cache-dir -r requirements.txt \
    && pip install --no-cache-dir . \
    && playwright install --with-deps chromium

WORKDIR /app/ui-navigator-backend

ENV AGENT_HEADLESS=true
ENV AGENT_INTERACTIVE_MODE=false

EXPOSE 8080
CMD ["/app/scripts/railway-start.sh"]
