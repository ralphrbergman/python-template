FROM python:3.13-slim-trixie as base

ENV PYTHONDONTWRITEBYTECODE=1 \
    PIP_NO_CACHE_DIR=1 \
    PYTHONUNBUFFERED=1 \
    APP_APPLICATION_LOGGING__DISK_LOGGING_ENABLED=0 \
    APP_PROJ_DIR=/app

WORKDIR /app

RUN useradd -m -u 1001 --shell /bin/bash appuser

COPY --chown=appuser:appuser pyproject.toml ./

COPY --chown=appuser:appuser src/ ./


FROM base AS prod

RUN pip install .

USER appuser

CMD [ "python", "main.py" ]
