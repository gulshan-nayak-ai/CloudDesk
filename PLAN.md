# Project 1 - Autonomous Customer Support & Resolution Platform

## Purpose

This catalog is the requirements index for CloudDesk. Acceptance criteria and tests should
reference the IDs below.

## Functional requirements

| ID | Requirement | Primary implementation surface | Acceptance / test |
|---|---|---|---|
| F1 | Create a ticket from email, chat, web, or API | `POST /api/v1/tickets` | Ticket CRUD and channel tests |
| F2 | Classify tickets into exactly 10 categories and produce a one-line summary | `SupervisorAgent.understand` | Classification accuracy >= 0.80 |
| F3 | Assess low/medium/high/critical severity with a reason | severity node and rules | Rules and specialist tests |
| F4 | Load customer, subscription, workspace, previous tickets, and memory notes | Customer context | Customer context tests |
| F5 | Return cited KB evidence from semantic and keyword retrieval, reranked | Knowledge agent and retriever | Retrieval hit-rate@3 >= 0.75 |
| F6 | Retrieve similar previously resolved cases | Knowledge agent | Similar-case tests |
| F7 | Produce probable causes and numbered troubleshooting steps | Troubleshooting agent | Diagnosis tests |
| F8 | Produce a resolution summary, customer reply, internal notes, and actions | Resolution agent | Resolution tests |
| F9 | Require human approval for consequential actions | Tool policy and approval node | Refund pause/approve/reject tests |
| F10 | Escalate policy cases to a named team | Escalation rules and agent | Escalation correctness >= 0.90 |
| F11 | Update ticket summary and customer memory after every run | summary and memory nodes | Workflow and memory tests |
| F12 | Approve/reject/escalate/reply/request-info from one ticket screen | ticket detail UI | Frontend and API workflow tests |
| F13 | Make nodes, tools, and LLM calls inspectable | workflow events API | Event/trace tests |
| F14 | Run offline in demo mode without an API key | fake LLM provider | Offline test suite |

## Non-functional requirements

| ID | Requirement |
|---|---|
| N1 | Supabase-compatible JWT authentication and role enforcement |
| N2 | Per-client fixed-window rate limiting |
| N3 | `X-Request-ID` on every response |
| N4 | Prompt-injection defence; ticket content is data |
| N5 | Output validation before customer-facing replies |
| N6 | Audit log for every state-changing request |
| N7 | No secrets in memory notes |
| N8 | Container deployment support for AWS, Azure, and GCP |

## Roles

- `viewer`: read-only access.
- `agent`: support workflows and replies; approval/rejection/escalation as permitted.
- `admin`: agent capabilities plus knowledge reindexing and settings.

## Categories

`login_issue, billing, api_failure, workspace_permissions, storage_quota,
integration, feature_request, account, security, other`

## Evaluation gates

- classification accuracy >= 0.80
- retrieval hit-rate@3 >= 0.75
- escalation correctness >= 0.90
- citation rate >= 0.90
- grounding rate >= 0.90
