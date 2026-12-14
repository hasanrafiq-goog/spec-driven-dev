# Solution Design SSOT: Living System Design Reference & Field Hardening

- **Feature**: `FEAT-006` ([spec.md](../../specs/006-living-design-and-field-hardening/spec.md))
- **Review Status**: `Approved` *(Gate 2 approved by human on 2026-12-14)*
- **Depth Mode**: `Condensed 1-Page Brief` *(template, workflow, documentation, and regression-test upgrade — zero new CLI commands, zero new runtime dependencies, zero new bundled template files)*
- **Referenced Contracts**: None (`docs/contracts/` unchanged; existing `Status: LOCKED` Immutability Law is strictly preserved and referenced by `docs/DESIGN.md`).

---

## 1. Executive Summary & Architectural Invariants

This release hardens Spec Kit's existing Two-Gate lifecycle (`clarify` → `plan` → `implement` → `converge`) with 8 field-validated improvements discovered during the 4-day multi-developer `/work/qiddiya-qreate` run:

1. **Approved-Only Living System Design (`docs/DESIGN.md`)**: Pure architectural design (zero sprint/task/ticket noise), structured by stable subsystems, linked from `README.md`, with its canonical skeleton embedded inline inside `templates/commands/plan.md` (zero new files in `.specify/templates/`).
2. **Replace-Not-Append Invariant**: At Gate 2 (`/speckit-plan`) and drift refresh (`/speckit-converge`), `docs/DESIGN.md` surgically updates only touched subsystem sections and supersedes obsolete prose in place (history stays in `docs/design/<feature>-solution-design.md` and Git).
3. **Contract Immutability Preservation**: `docs/DESIGN.md` indexes `docs/contracts/*.md` and never mutates or overrides a `Status: LOCKED` contract (breaking contract changes still require a human-approved `v2`).
4. **Diagram + Prose Parity & Optional Agent/Tool Catalog**: Every Mermaid diagram in feature Solution Designs and `docs/DESIGN.md` pairs with a Component & Flow Breakdown prose section; multi-agent features gain an optional `Agent & Tool Catalog (Implementation Hints)` section.
5. **Cross-Feature Context Continuity, Agentic Observability & Synced Artifacts Table**: `/speckit-clarify` reads `docs/DESIGN.md`, `docs/contracts/*.md`, and prior Confirmed Intent blocks before Question #1, probes multi-agent graph/trace observability, and emits a compact Synced Artifacts Summary Table on completion.
6. **Hygiene Guardrails**: Idempotent auto-`.gitignore` for `specs/*/spikes/` and `.specify/prototypes/` (with advisory warning for out-of-band spike outputs), plus non-blocking `WARNING` + snippet for committed `uv.lock` repos missing `tool.uv.required-environments`.

---

## 2. Lifecycle Synchronization Topology

```mermaid
flowchart TD
    Clarify["/speckit-clarify (Gate 1)"] -->|"Reads before Q1"| Living["docs/DESIGN.md (Approved-Only)"]
    Clarify -->|"Reads immutable law"| Contracts["docs/contracts/*.md (LOCKED)"]
    Clarify -->|"Drafts & emits Synced Table"| FeatDesign["docs/design/<feature>-solution-design.md (DRAFT)"]
    Clarify -->|"Mode C auto-.gitignore"| GitIgnore[".gitignore (specs/*/spikes/, .specify/prototypes/)"]

    FeatDesign -->|"Gate 2 Human Approval (/speckit-plan)"| Plan["/speckit-plan (Gate 2)"]
    Plan -->|"Surgical Replace-Not-Append Merge"| Living
    Plan -->|"Links if missing"| Readme["README.md"]

    Plan --> Impl["/speckit-implement"]
    Impl -->|"Auto-.gitignore + uv.lock WARNING"| Hygiene["Repo Hygiene Checks"]

    Impl --> Converge["/speckit-converge"]
    Converge -->|"Drift Audit & Refresh"| Living
    Converge -->|"Lens 2 uv.lock WARNING + Contract Diff Gate"| Hygiene
```

### Component & Flow Breakdown

- **`/speckit-clarify` (`templates/commands/clarify.md`)**:
  - *Inputs*: Active `spec.md`, `docs/DESIGN.md`, `docs/contracts/*.md`, prior `specs/*/spec.md` Confirmed Intent blocks.
  - *Responsibilities*: Autonomous Fact Hunting across prior features (never re-asking locked decisions; surfacing intentional pivots for explicit human override), probing Agentic Observability & Graph Visibility on multi-agent features, auto-`.gitignore` enforcement before Mode C spike writes, drafting `docs/design/<feature>-solution-design.md` with Diagram + Prose Parity, and emitting the Synced Artifacts Summary Table.
  - *Boundaries*: Strictly forbidden from writing unapproved `DRAFT` content into `docs/DESIGN.md` or mutating `Status: LOCKED` contracts.
- **Solution Design Template (`templates/solution-design-template.md`)**:
  - *Responsibilities*: Enforces Diagram + Prose Parity (`### Component & Flow Breakdown` paired with every Mermaid diagram) and provides the optional `## Agent & Tool Catalog (Implementation Hints)` section for multi-agent/LLM features.
- **`/speckit-plan` (`templates/commands/plan.md`)**:
  - *Inputs*: Human-approved `docs/design/<feature>-solution-design.md` at Gate 2.
  - *Responsibilities*: Embeds the canonical pure-architecture `docs/DESIGN.md` subsystem skeleton inline (System Overview, Core Pipelines/Subsystems, Component & Agent Catalog, Data & Storage, Locked Contracts Index, Security & Invariants), initializes or surgically merges touched subsystems using Replace-Not-Append, forbids sprint/task/ticket noise, and ensures `README.md` links to `docs/DESIGN.md`.
- **`/speckit-implement` (`templates/commands/implement.md`) & `/speckit-converge` (`templates/commands/converge.md`)**:
  - *Responsibilities*: Enforce idempotent `.gitignore` entries (`specs/*/spikes/`, `.specify/prototypes/`), emit non-blocking `WARNING` + `tool.uv.required-environments` snippet when `uv.lock` is committed without multi-OS markers, and audit/refresh `docs/DESIGN.md` at convergence to eliminate implementation drift.

---

## 3. Verification & Out-of-Scope Boundaries

- **Offline Verification**: Add dedicated parity & regression tests in `tests/` validating all 8 rules across `templates/solution-design-template.md`, `templates/commands/{clarify,plan,implement,converge}.md`, and `README.md`, then run the full `pytest` suite (`PATH="$PWD/.venv/bin:$PATH" .venv/bin/python -m pytest`).
- **Explicit Out of Scope**: No new CLI commands or `/speckit-resume`, no new external skills, no new files in `templates/` (so integration inventory manifests remain untouched), no new Python dependencies, no auto-ignoring non-Spec-Kit directories, and no blocking single-OS `uv.lock` repos.
