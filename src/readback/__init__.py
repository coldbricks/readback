"""readback: validation via echo-confirmation."""

from __future__ import annotations

from typing import Callable, TypeVar

__all__ = ["ReadbackError", "readback"]
__version__ = "0.1.0"

T = TypeVar("T")


class ReadbackError(ValueError):
    """Raised when a confirm function returns a value that does not match."""

    def __init__(self, expected: object, got: object) -> None:
        self.expected = expected
        self.got = got
        super().__init__(f"readback mismatch: expected {expected!r}, got {got!r}")


def readback(value: T, confirm_fn: Callable[[], T]) -> T:
    """Return *value* after confirming the echo from *confirm_fn* matches.

    Parameters
    ----------
    value:
        The value that was sent / written / commanded.
    confirm_fn:
        Zero-arg callable that returns the echoed / read-back value.

    Raises
    ------
    ReadbackError
        If ``confirm_fn()`` does not equal ``value``.
    """
    if not callable(confirm_fn):
        raise TypeError("confirm_fn must be callable")
    got = confirm_fn()
    if got != value:
        raise ReadbackError(expected=value, got=got)
    return value
