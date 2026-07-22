# readback

[![PyPI](https://img.shields.io/pypi/v/readback.svg)](https://pypi.org/project/readback/)
[![Python Versions](https://img.shields.io/pypi/pyversions/readback.svg)](https://pypi.org/project/readback/)
[![CI](https://github.com/coldbricks/readback/actions/workflows/ci.yml/badge.svg)](https://github.com/coldbricks/readback/actions)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

Validation via echo-confirmation. Send a value, read it back through a confirm function, and fail closed on mismatch — the classic command-then-verify pattern used in safety and control systems.

## Install

```bash
pip install readback
```

## Quickstart

```python
from readback import readback, ReadbackError

sent = {"motor": "arm", "rpm": 1200}
confirmed = readback(sent, confirm_fn=lambda: {"motor": "arm", "rpm": 1200})
assert confirmed == sent

try:
    readback(sent, confirm_fn=lambda: {"motor": "arm", "rpm": 0})
except ReadbackError as e:
    assert e.expected == sent
    assert e.got["rpm"] == 0
```

## Why this exists

- Catch write/read skew before acting on a bad state
- Fail closed with structured `expected` / `got` on mismatch
- Zero dependencies; works anywhere Python runs

## API

| Symbol | Description |
|--------|-------------|
| `readback(value, confirm_fn)` | Confirm echo matches; return value |
| `ReadbackError` | Mismatch error with `.expected` and `.got` |

## Related packages

Part of the coldbricks micro-library suite (small, typed, zero-dependency helpers):

| Package | Role |
|---------|------|
| [`buzzkill`](https://github.com/coldbricks/buzzkill) | Guaranteed shutdown callbacks |
| [`aftercare`](https://github.com/coldbricks/aftercare) | Reverse-order teardown |
| [`fluffer`](https://github.com/coldbricks/fluffer) | Startup pre-warm |
| [`edging`](https://github.com/coldbricks/edging) | Token-bucket rate limit |
| **readback** | Echo-confirmation validation |
| [`hearback`](https://github.com/coldbricks/hearback) | Output re-validation decorator |
| [`agecheck`](https://github.com/coldbricks/agecheck) | Timezone-correct age thresholds |
| [`transponder`](https://github.com/coldbricks/transponder) | State broadcast on change |

## Development

```bash
pip install -e ".[dev]"
pytest -q
ruff check .
mypy src
```

## Roadmap

This is an early **0.1.0** release (Alpha) with active development planned:

- Tolerance / partial-match policies
- Async confirm functions
- Structured logging of mismatch traces

## License

MIT © Coldbricks — coldbricks@gmail.com
