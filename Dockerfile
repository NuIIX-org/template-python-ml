# syntax=docker/dockerfile:1
FROM python:3.15-slim AS base

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    UV_SYSTEM_PYTHON=1

WORKDIR /app

COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/
COPY pyproject.toml README.md LICENSE ./
COPY src ./src

RUN uv pip install --no-cache .

RUN useradd --create-home --shell /bin/bash appuser
USER appuser

CMD ["python", "-m", "project_pkg.core"]
