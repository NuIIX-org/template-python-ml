# Ruff Static Analysis & Formatting Guide (`RUFF.md`)

`pyproject.toml` configures **Ruff** for Python `3.12+` linting, import sorting, security checks (`flake8-bandit`), complexity limits (`max-complexity = 10`), and Google-style docstrings (`D`).

```bash
ruff check src tests
ruff format --check src tests
```

## `# noqa` Policy

- Inline `# noqa: <CODE>` is allowed only for verified false positives and must include a concise justification comment.
- Broad `# noqa` without an explicit rule code is prohibited.
