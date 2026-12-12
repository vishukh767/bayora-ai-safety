# Bayora: Zero-Knowledge AI Safety Mediation Gateway

FastAPI mediation proxy, deterministic pre/post-inference guardrails (`blue_guard.py`), constant-time timing-padding fence (`2.000 s`), and a SHA-256 hash-chained SQLite audit ledger (`ledger.py`) with HMAC-salted probe tracking and tamper detection.

## Quickstart
```bash
pip install fastapi uvicorn httpx starlette pytest
python -m uvicorn broker:app --host 127.0.0.1 --port 8000
pytest test_bayora_integration.py -v
```
