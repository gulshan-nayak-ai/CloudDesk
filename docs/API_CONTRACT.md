# CloudDesk API Contract

This document is the route/type source of truth once the API is implemented. It must stay in sync
with `backend/app/schemas` and `frontend/lib/types.ts`.

## Conventions

- API prefix: `/api/v1`, except unprefixed health routes.
- Bearer JWT authentication unless a route is explicitly public.
- Errors: `{ "detail": string }`.
- Request tracing: `X-Request-ID` is returned on every response.
- State-changing requests are audited.

## Route groups

| Group | Intended routes |
|---|---|
| Auth | login/session-style routes |
| Dashboard | dashboard summary |
| Tickets | create/read/update/list, run, workflow, events, reply, request-info, escalate |
| Approvals | approve/reject |
| Customers | customer and customer-detail resources |
| Knowledge | search and admin reindex |
| Escalations | escalation resources |
| Agents | workflow graph/node metadata |
| Audit | audit records |
| Settings | application settings |
| MCP | exposed read/write-per-policy tool metadata |

## Ticket workflow routes

- `POST /api/v1/tickets/{id}/run`: start a workflow run; returns `202 {workflow_id}`.
- `GET /api/v1/tickets/{id}/workflow`: poll workflow state.
- `GET /api/v1/tickets/{id}/events`: inspect workflow events.
- `POST /api/v1/tickets/{id}/reply`: send an approved customer reply.
- `POST /api/v1/tickets/{id}/request-info`: request customer information.
- `POST /api/v1/tickets/{id}/escalate`: escalate a ticket.

## Approval routes

- `POST /api/v1/approvals/{id}/approve`
- `POST /api/v1/approvals/{id}/reject`

## Health routes

- `/health`
- `/health/live`: no I/O; liveness
- `/health/ready`: database, Redis, vector store, and LLM readiness

## Conflict behavior

- Starting a run while a ticket is already waiting on approval returns 409.
- Resuming a run that is not paused returns 409.

## Contract update rule

Endpoint or type changes require simultaneous updates to this file, backend schemas, and frontend
types.
