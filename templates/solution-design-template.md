# Solution Design SSOT: [FEATURE NAME]

- **Feature**: `[FEAT-###]` ([spec.md](../../specs/[###-feature-name]/spec.md))
- **Review Status**: `Draft (Pending Human Review)` *(transitions to `Approved` at Gate 2 in `__SPECKIT_COMMAND_PLAN__`)*
- **Depth Mode**: `Full Multi-Pipeline SSOT` *(or `Condensed 1-Page Brief` for small single-module features)*
- **Referenced Contracts**:
  - `[docs/contracts/<domain>-v1.md](../contracts/<domain>-v1.md)` — `Status: DRAFT` *(locks to `Status: LOCKED (Human Approved)` upon Gate 2 approval; brownfield interfaces use `Capture-on-Touch` baseline)*

---

## 1. Executive Summary & Architectural Invariants

[Concise summary of problem, confirmed intent, and non-negotiable invariants settled during Gate 1 Socratic clarification.]

---

## 2. System Architecture & Topology

> Use valid **Mermaid** fenced blocks (`flowchart TD` / `sequenceDiagram`) in this document; never raw ASCII boxes.

```mermaid
flowchart TD
    Caller["External Caller / UI / Existing UAT Tool"] --> API["Headless API / CLI Seam"]
    API --> Core["Core Domain Services & Orchestrator"]
    Core --> Store["Storage / Audit / External Dependencies"]
```

---

## 3. Core Pipelines & Async Job Lifecycle

[Document every core pipeline inline (e.g., generation, evaluation, ingestion, sync) rather than deferring to separate ADRs.]

```mermaid
flowchart TD
    Start["Request Accepted (idempotency_key)"] --> Running["Async Pipeline Stages"]
    Running --> Verify["Automated Verification / Evaluation"]
    Verify --> Ready["Ready for Human Review / Release"]
```

---

## 4. Public Contracts & Cross-Feature Immutability (`docs/contracts/`)

> Approving this Solution Design at **Gate 2** locks all referenced contracts below as **`Status: LOCKED (Human Approved)`**. No AI agent or future feature (`A002+`) may mutate a `LOCKED` contract; breaking changes require a human-approved `v2`.

| Contract File | Boundary Type | Owner Feature | Status | Summary |
| --- | --- | --- | --- | --- |
| `docs/contracts/<domain>-v1.md` | `REST API` / `Data Schema` / `CLI` / `Agent Seam` | `FEAT-###` | `DRAFT` | [Summary of public interface & invariants] |

---

## 5. Data Storage, Security & Out-of-Scope Boundaries

- **Storage & Lineage**: [Exact tables, buckets, paths, retention]
- **Security & Auth**: [AuthN/Z boundaries, secret isolation, upstream guardrails]
- **Explicit Out of Scope**: [Non-goals locked during Gate 1]
