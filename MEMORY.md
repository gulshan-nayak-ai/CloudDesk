# Locked Facts and Honest Status

## Locked facts

- Project: Autonomous Customer Support & Resolution Platform for fictional SaaS CloudDesk.
- Intended users: support viewers, agents, and administrators.
- Core pipeline: Understand -> Classify -> Investigate -> Retrieve -> Troubleshoot -> Decide ->
  Resolve -> Act -> Escalate -> Remember.
- Policy decisions must win over model probability for policy cases.
- Consequential account, billing, reset, and deletion actions require recorded human approval.
- Prompt-injected ticket instructions are untrusted data.
- Customer-facing replies require output validation.
- Demo operation must work without a real LLM/API key.
- `CLAUDE.md` is the project source of truth; `docs/API_CONTRACT.md` is the route/type source of truth.
- Repository remote: `https://github.com/anulsasidharan/CloudDesk.git`.

## Current repository status

- Implemented/validated locally: a minimal UV Python skeleton and project metadata.
- In progress: runtime skeleton.
- Not implemented in this repository snapshot: FastAPI backend, Next.js frontend, agents, RAG,
  persistence, deployment assets, and full test suite.
- No cloud credentials have been used.
- No real cloud resource has been applied.
- GitHub workflows have not been proven until the repository is pushed with required configuration.

## Decisions

- SQLite is the offline demo datastore unless explicitly changed.
- `VECTOR_STORE=memory`, fake embeddings/provider, and fakeredis are expected for offline tests.
- `database/schema.sql` is the authority for database tables once implemented.
- Stage 17 (Agentic DevOps) is optional for core completion.

## Update rule

Move facts here when they are agreed and stable. Update implementation and validation status
separately; never describe local-only work as deployed or passing in CI.
