# AI Assistant Engineering Invariants (`AGENTS.md`)

## 1. Universal Rules

- Never commit directly to `main`; use `<type>/issue-<N>-<slug>` or `<type>/<slug>` branches.
- Follow Conventional Commits (`<type>(<scope>): <imperative lowercase description>`).
- Never commit secrets, `.env` files, datasets, or binary checkpoints.
- Document significant architectural decisions in `docs/adr/NNNN-title.md`.

## 2. Python / ML Invariants

- Enforce strict chronological / group-aware splits; fit scalers/statistics strictly on training data only (`Zero Data Leakage`).
- Prefer vectorized NumPy/Polars/PyTorch operations over explicit Python loops.
- Every function must carry complete type annotations (`mypy --strict`) and Google-style docstrings.

## 3. Mandatory Verification Gate

```bash
uv run ruff check src tests
uv run ruff format --check src tests
uv run mypy --strict src tests
uv run bandit -c pyproject.toml -r src
uv run pytest --cov=src/project_pkg --cov-fail-under=85
```
