# GitHub Copilot Code Review Instructions

Follow [`AGENTS.md`](../AGENTS.md), [`CODE_STYLE.md`](../CODE_STYLE.md), [`RUFF.md`](../RUFF.md), and [`TESTING.md`](../TESTING.md) as the authoritative engineering standards when reviewing Pull Requests.

## PR Review Checklist (Python / ML)

1. **Zero Data Leakage & ML Integrity:**
   - Flag any train/validation/test mixing, random/K-Fold splits on time-series or grouped data, or global scaling/feature computation performed before splitting.
   - Verify streaming or sequential models score before updating state (no lookahead bias).
2. **Type Safety & Vectorization:**
   - Enforce Python 3.12+ annotations (`from __future__ import annotations`, `X | Y`, built-in generics) compatible with `mypy --strict` and Google-style docstrings.
   - Flag explicit Python `for` loops over Pandas/Polars DataFrames or NumPy/PyTorch tensors when vectorized operations apply.
3. **Security & Resilience:**
   - Reject hardcoded secrets/tokens, `print()` calls in `src/`, bare `except:` / blind `except Exception: pass`, `torch.load` without `weights_only=True`, and unparameterized SQL queries.
4. **Testing & Governance:**
   - Verify new behavior or bug fixes include `pytest` unit/regression tests maintaining `>= 85%` branch coverage.
   - Flag undocumented changes to public interfaces or invariants missing a `docs/adr/` entry.
5. **BYOK & External Provider Model Sync:**
   - Where BYOK or external providers are used, verify startup/pre-load logic queries every integrated provider to actualize available models dynamically (no hardcoded-only catalogs) and exposes the full model list per provider for user selection.
