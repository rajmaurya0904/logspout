"""Smoke test: package imports cleanly. Replace/extend as modules land."""

import logspout


def test_version_is_set() -> None:
    assert logspout.__version__
