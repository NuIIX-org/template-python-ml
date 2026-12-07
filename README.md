# <PROJECT_NAME>

[![Python CI Quality Gate](https://github.com/NuIIX-org/template-python-ml/actions/workflows/ci.yml/badge.svg)](https://github.com/NuIIX-org/template-python-ml/actions/workflows/ci.yml)
[![CodeQL](https://github.com/NuIIX-org/template-python-ml/actions/workflows/codeql.yml/badge.svg)](https://github.com/NuIIX-org/template-python-ml/actions/workflows/codeql.yml)
[![License: Apache-2.0](https://img.shields.io/badge/License-Apache_2.0-blue.svg)](LICENSE)
[![Open in GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/NuIIX-org/template-python-ml)

> Production Python 3.12+ ML & API service template built with `uv`, `Ruff`, `Mypy --strict`, `Pytest`, `Bandit`, `Gitleaks`, `CodeQL`, `GHCR`, and DevContainers.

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

## Container & Environments

- Multi-stage non-root [Dockerfile](Dockerfile) published to `ghcr.io` via [container.yml](.github/workflows/container.yml).
- Deployments target `staging` (`main` / manual dispatch) and `production` (`v*.*.*` tags / manual dispatch).

## Documentation

- [AGENTS.md](AGENTS.md) — AI assistant architectural invariants and verification protocol
- [GIT_WORKFLOW.md](GIT_WORKFLOW.md) — Branching, Conventional Commits, and PR rules
- [CODE_STYLE.md](CODE_STYLE.md) — Typing, docstrings, and clean code standards
- [RUFF.md](RUFF.md) — Ruff linter and formatter rules
- [TESTING.md](TESTING.md) — Testing pyramid and ML anti-leakage policy
- [docs/DESIGN.md](docs/DESIGN.md) — System design and data flow
- [docs/adr/README.md](docs/adr/README.md) — Architecture Decision Records
