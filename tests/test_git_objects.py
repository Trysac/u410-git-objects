"""Behavior tests for the public API of git_objects."""

from __future__ import annotations

import git_objects


def test_version_is_semver() -> None:
    parts = git_objects.__version__.split(".")
    assert len(parts) == 3
    assert all(part.isdigit() for part in parts)
