# Phase Plan

This plan follows `CLAUDE.md`. Update it before implementation when it conflicts with that file.

## Phase 1 - Runtime skeleton

- Status: in progress
- Goal: establish backend/frontend/runtime structure and offline configuration.
- Files: application entrypoints, environment template, base tooling.
- PRD: N1, N8, F14 foundation.
- Tests: startup/configuration smoke tests.
- Demo checkpoint: the project can start in fake/offline mode.
- Exit: documented run commands and baseline tooling work.

## Phase 2 - Persistence and demo data

- Goal: SQLAlchemy entities and SQLite/Postgres-compatible demo persistence.
- Files: `backend/app/models/entities.py`, repositories, database DDL/migrations, seed service.
- PRD: F1, F4.
- Tests: CRUD, seed, and migration/schema tests.
- Demo checkpoint: bootstrapped demo data is available.
- Exit: clean create/seed cycle on SQLite.

## Phase 3 - Identity and request guards

- Goal: JWT auth, RBAC, request IDs, rate limiting, audit, and middleware.
- Files: core security/config, middleware, auth API.
- PRD: N1-N3, N6.
- Tests: 401/403, request ID, rate limit, audit.
- Demo checkpoint: roles are enforced through demo login.
- Exit: no route bypasses auth policy.

## Phase 4 - Support API

- Goal: ticket, customer, approval, escalation, event, and reply API surfaces.
- Files: `backend/app/api`, schemas, services, repositories.
- PRD: F1, F12.
- Tests: API contract and RBAC tests.
- Demo checkpoint: ticket lifecycle can be exercised via API.
- Exit: contract matches `docs/API_CONTRACT.md`.

## Phase 5 - Knowledge pipeline

- Goal: ingest, chunk, embed, index, and retrieve knowledge articles.
- Files: `rag/*`, knowledge API.
- PRD: F5, F6.
- Tests: ingest, retrieval modes, RRF, rerank, filters.
- Demo checkpoint: known articles retrieve offline.
- Exit: retrieval thresholds pass locally.

## Phase 6 - Tools and policy

- Goal: registry, permissioned tools, timeouts, and approval policy.
- Files: `backend/app/tools/*`.
- PRD: F9.
- Tests: policy and tool failure tests.
- Demo checkpoint: consequential tool plans pause.
- Exit: all tool execution uses the registry.

## Phase 7 - Rules and guardrails

- Goal: deterministic category/severity/escalation rules and output/injection guardrails.
- Files: `agents/rules.py`, guardrail core modules.
- PRD: F2, F3, F10, N4, N5.
- Tests: injection, policy escalation, severity, output validation.
- Demo checkpoint: policy cases and CD-1013 cannot bypass rules.
- Exit: rules override model judgement safely.

## Phase 8 - Specialist agents

- Goal: implement support supervisor and specialist agents with structured outputs.
- Files: `agents/specialists/*`, prompts and schemas.
- PRD: F2-F8.
- Tests: one focused specialist test per behavior.
- Demo checkpoint: each specialist runs with fake provider.
- Exit: no free-text parsing in structured agent outputs.

## Phase 9 - Workflow graph and trace

- Goal: LangGraph orchestration, checkpointer, state reducers, and telemetry.
- Files: `agents/graph.py`, state/checkpointer/nodes.
- PRD: F13.
- Tests: graph shape/routing/risk/e2e.
- Demo checkpoint: workflow progresses and is inspectable.
- Exit: every node completes and records trace events.

## Phase 10 - Approval and escalation

- Goal: interrupt/resume approvals, rejection routing, and escalation execution.
- Files: graph approval nodes, approval/escalation services.
- PRD: F9, F10.
- Tests: refund pause/approve/reject and policy escalation.
- Demo checkpoint: CD-1002 pauses and resumes.
- Exit: no consequential action executes without a recorded decision.

## Phase 11 - Memory

- Goal: short-term and long-term memory facades and secret scrubbing.
- Files: `memory/*`, memory nodes.
- PRD: F11, N7.
- Tests: recall, write, dedupe, scrub.
- Demo checkpoint: resolved ticket memory is durable and sanitized.
- Exit: prohibited memory content is rejected.

## Phase 12 - Agent console

- Goal: role-aware Next.js ticket operations and workflow console.
- Files: `frontend/app`, components, typed API client.
- PRD: F12, F13.
- Tests: frontend unit tests and API integration.
- Demo checkpoint: ticket screen supports reply/request-info/escalation/approval.
- Exit: viewers cannot execute actions.

## Phase 13 - Evaluation and delivery

- Goal: offline evaluation, containers, CI, deployment guidance, and smoke tests.
- Files: `tests/evaluation`, deployment assets, CI.
- PRD: F14, N8.
- Tests: evaluation thresholds and deployment checks.
- Demo checkpoint: full offline demo and smoke test.
- Exit: local gates pass; cloud status is not overstated.
