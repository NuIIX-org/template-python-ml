"""Core domain primitives for <PROJECT_NAME>."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class HealthStatus:
    """Represents a deterministic service readiness state.

    Attributes:
        service: Human-readable service identifier.
        version: Semantic version string of the package.
        ready: Whether core invariants and runtime checks pass.
    """

    service: str
    version: str
    ready: bool = True


def get_health_status(service: str = "<PROJECT_NAME>", version: str = "0.1.0") -> HealthStatus:
    """Build a validated health status payload.

    Args:
        service: Service name included in the status response.
        version: Package semantic version string.

    Returns:
        Immutable HealthStatus dataclass instance.

    Raises:
        ValueError: If `service` or `version` is empty after stripping whitespace.
    """
    normalized_service = service.strip()
    normalized_version = version.strip()
    if not normalized_service:
        raise ValueError("service must be a non-empty string")
    if not normalized_version:
        raise ValueError("version must be a non-empty string")
    return HealthStatus(service=normalized_service, version=normalized_version, ready=True)
