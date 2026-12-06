# <PROJECT_NAME>

> Brief summary of what `<PROJECT_NAME>` solves, key metrics, and architecture.

---

## Quick Start

```bash
uv sync --all-extras
uv run pytest
```

## Quality Gates

```bash
uv run ruff check src tests
uv run ruff format --check src tests
uv run mypy --strict src tests
uv run bandit -c pyproject.toml -r src
uv run pytest --cov=src/project_pkg --cov-fail-under=85
```

## Documentation

- [AGENTS.md](AGENTS.md) — AI assistant architectural invariants and verification protocol
- [GIT_WORKFLOW.md](GIT_WORKFLOW.md) — Branching, Conventional Commits, and PR rules
- [CODE_STYLE.md](CODE_STYLE.md) — Typing, docstrings, and clean code standards
- [RUFF.md](RUFF.md) — Ruff linter and formatter rules
- [TESTING.md](TESTING.md) — Testing pyramid and ML anti-leakage policy
- [docs/DESIGN.md](docs/DESIGN.md) — System design and data flow
- [docs/adr/README.md](docs/adr/README.md) — Architecture Decision Records
