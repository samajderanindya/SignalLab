# ORBIT — isolated M1 foundation

This directory is an isolated ORBIT implementation workspace on branch `orbit/m0-foundation`. It does not replace the SignalLab Android prototype or alter `main`.

## Current scope
- FastAPI service bootstrap and health endpoints.
- Explicit data-rights classification gate.
- Paper-only order domain model and simulator.
- Tests for fail-closed licensing and paper-only execution.

## Not implemented yet
Authentication, tenant persistence, market-data connectors, broker adapters, live trading, billing, production deployment and customer-facing UI.

## Run locally
Python 3.11+ recommended.

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
uvicorn orbit.main:app --reload
pytest
```

The API is research/paper-only. There is deliberately no live broker adapter or route.
