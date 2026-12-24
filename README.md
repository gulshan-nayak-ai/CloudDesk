# CloudDesk

CloudDesk is the implementation repository for an autonomous customer support and resolution
platform. The project requirements and build plan are in `CLAUDE.md`, `PLAN.md`, and
`PLAN_PHASE.md`.

## Repository status

This snapshot currently contains the UV/Python project skeleton. The full backend, frontend,
agents, RAG pipeline, tests, and deployment assets described in `CLAUDE.md` are not yet present.

## Offline baseline

Python 3.12 is required.

```powershell
uv sync
uv run clouddesk
```

Additional commands defined in `CLAUDE.md` (for example `make test`, `make backend`,
`make demo`, and frontend/deployment commands) depend on the corresponding project structure
being implemented.
