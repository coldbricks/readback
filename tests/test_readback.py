"""Tests for readback."""

from __future__ import annotations

import pytest

from readback import ReadbackError, readback, __version__


def test_version() -> None:
    assert __version__ == "0.1.0"


def test_match_returns_value() -> None:
    sent = {"motor": "arm", "rpm": 1200}
    confirmed = readback(sent, confirm_fn=lambda: {"motor": "arm", "rpm": 1200})
    assert confirmed == sent


def test_mismatch_raises_with_expected_got() -> None:
    sent = {"motor": "arm", "rpm": 1200}
    with pytest.raises(ReadbackError) as ei:
        readback(sent, confirm_fn=lambda: {"motor": "arm", "rpm": 0})
    assert ei.value.expected == sent
    assert ei.value.got["rpm"] == 0


def test_confirm_fn_must_be_callable() -> None:
    with pytest.raises(TypeError):
        readback(1, confirm_fn=None)  # type: ignore[arg-type]


def test_scalar_match() -> None:
    assert readback(42, confirm_fn=lambda: 42) == 42
