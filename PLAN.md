# Product development plan

Each round completes one feature or repair. Future items are planned, not implemented claims.

## Current round

model-listing

## Roadmap

### health-check — Health Check Endpoint

Status: done

Acceptance:
- GET /health returns 200 with JSON status
- GET /api/status returns 200 with system info

Implementation: `prism_observatory/health.py`

Tests: `tests/test_health.py`

### model-listing — Model Listing Endpoint

Status: planned

Acceptance:
- GET /api/models returns list of available models
- Supports pagination and filtering

Implementation: `prism_observatory/models.py`

Tests: `tests/test_models.py`

