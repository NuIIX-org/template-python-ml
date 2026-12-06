"""Unit tests for core health status primitives."""

from __future__ import annotations

import pytest

from project_pkg.core import HealthStatus, get_health_status


def test_get_health_status_defaults() -> None:
    """Verify default health status fields and readiness flag."""
    status = get_health_status()
    assert isinstance(status, HealthStatus)
    assert status.service == "<PROJECT_NAME>"
    assert status.version == "0.1.0"
    assert status.ready is True


def test_get_health_status_rejects_empty_inputs() -> None:
    """Verify empty service or version strings raise ValueError."""
    with pytest.raises(ValueError, match="service"):
        get_health_status(service="   ")
    with pytest.raises(ValueError, match="version"):
        get_health_status(version="")
