# AI Assistant Engineering Invariants (`AGENTS.md`)

## 1. Universal Rules

- Never commit directly to `main`; use `<type>/issue-<N>-<slug>` or `<type>/<slug>` branches.
- Follow Conventional Commits (`<type>(<scope>): <imperative lowercase description>`).
- Never commit secrets, `.env` files, datasets, or binary checkpoints.
- Document significant architectural decisions in `docs/adr/NNNN-title.md`.
- **BYOK & External Providers (Mandatory):** Whenever external AI/LLM/API providers or BYOK (Bring Your Own Key) are used, implement automatic model synchronization during application startup/pre-load (before entering interactive state, and whenever keys/providers change): query all integrated providers' live model-listing endpoints, actualize available models dynamically (never relying solely on hardcoded static lists), and expose the full, unfiltered list of models from each provider for user selection.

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
