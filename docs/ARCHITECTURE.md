# CloudDesk Architecture

## System view

Browser -> Next.js frontend -> FastAPI API -> LangGraph support workflow -> agents, RAG, tools,
memory, and data stores.

## Components

- Next.js 15 App Router provides the support console.
- FastAPI provides `/api/v1` REST endpoints, auth, middleware, and workflow orchestration.
- LangGraph orchestrates specialists and human-in-the-loop approvals.
- SQLAlchemy repositories persist domain and workflow data.
- SQLite/Postgres-compatible SQL is used for offline demo/cloud portability.
- Redis/fakeredis provides short-term memory, cache, and rate-limit state.
- An in-memory/Qdrant vector store provides knowledge retrieval.
- The fake LLM provider enables offline demo and test operation.

## Runtime flow

1. UI creates or selects a ticket.
2. API creates a workflow run and background task.
3. Graph executes specialist nodes and writes state/events.
4. Approval-required plans interrupt the graph.
5. A human approves/rejects or the policy routes to escalation.
6. Resolution actions execute through the tool registry.
7. Summary and memory nodes update persistent state.

## Layering

API, services, repositories, core, tools, agents, RAG, memory, integrations, and frontend are kept
separate according to `CLAUDE.md`. Cross-layer shortcuts require refactoring rather than exceptions.

## Data stores

- SQLAlchemy/SQL: tickets, customers, subscriptions, workspaces, workflow state/events, approvals,
  escalations, memory, audit.
- Redis/fakeredis: short-term state/cache/rate limiting.
- Vector store: knowledge chunks.
- Optional checkpoints: SQLite or in-memory checkpointer.

## Security and observability

JWT, RBAC, request IDs, fixed-window rate limiting, audit logging, prompt-injection defences,
customer-output validation, and secret scrubbing are required. Workflow traces expose decisions,
calls, evidence, timings, usage, and errors without hidden prompts or chain-of-thought.
