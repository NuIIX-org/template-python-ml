.PHONY: setup lint format typecheck security test check clean

setup:
	uv sync --all-extras
	uv run pre-commit install --install-hooks

lint:
	uv run ruff check src tests

format:
	uv run ruff format --check src tests

typecheck:
	uv run mypy --strict src tests

security:
	uv run bandit -c pyproject.toml -r src

test:
	uv run pytest --cov=src/project_pkg --cov-report=term-missing --cov-fail-under=85

check: lint format typecheck security test

clean:
	rm -rf .pytest_cache .mypy_cache .ruff_cache htmlcov .coverage dist build
