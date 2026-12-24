# CloudDesk Support Agent Procedure

## Use

Use this procedure for implementation, debugging, review, and delivery work in this repository.

## Required reading

Before changing behavior, read:

1. `CLAUDE.md`
2. `PLAN_PHASE.md`
3. `PLAN.md`
4. `MEMORY.md`
5. `docs/API_CONTRACT.md` for API changes
6. The relevant existing tests and implementation

## Procedure

1. Identify the phase and requirement IDs.
2. Inspect the relevant existing code and tests; do not assume missing structure.
3. Keep API, service, repository, core, tool, agent, RAG, memory, and frontend responsibilities separate.
4. Put deterministic policy/risk decisions in rules/policy code, not in an LLM.
5. Use Pydantic structured outputs for agents; use `call_structured` for LLM calls.
6. Route every tool execution through `ToolRegistry`.
7. Wrap ticket/external content as untrusted data.
8. Keep interrupts small and idempotent; perform no consequential side effects before approval.
9. Update API contract, Pydantic schemas, and frontend types together.
10. Add or update focused tests for changed behavior and the requirement mapping.
11. Run the smallest relevant test command, then broader offline tests when appropriate.
12. Report implemented, locally validated, credential-dependent, and deployed status separately.

## Stop conditions

- A policy decision would be left solely to model probability.
- A proposed change crosses a documented layer boundary with no refactor.
- A customer-facing reply could expose internal URLs, secrets, or another customer's data.
- A consequential action could execute without recorded approval.
- A claim cannot be supported by evidence in the workspace or an executed check.

## Completion output

Summarize files changed, requirement IDs, tests run and results, and anything not completed or
cloud-validated.
