---
description: Execute the implementation planning workflow using the plan template to generate design artifacts.
handoffs:
  - label: Create Tasks
    agent: speckit.tasks
    prompt: Break the plan into tasks
    send: true
  - label: Create Checklist
    agent: speckit.checklist
    prompt: Create a checklist for the following domain...
scripts:
  sh: scripts/bash/setup-plan.sh --json
  ps: scripts/powershell/setup-plan.ps1 -Json
  py: scripts/python/setup_plan.py --json
---

## User Input

```text
$ARGUMENTS
```

You **MUST** consider the user input before proceeding (if not empty).

## Pre-Execution Checks

**Check for extension hooks (before planning)**:
- Check if `.specify/extensions.yml` exists in the project root.
- If it exists, read it and look for entries under the `hooks.before_plan` key
- If the YAML cannot be parsed or is invalid, do not skip silently: tell the user that `.specify/extensions.yml` could not be read (include the parser error) and that no hooks were checked, including any mandatory (`optional: false`) hooks registered there, then halt immediately with a fatal error.
- Filter out hooks where `enabled` is explicitly `false`. Treat hooks without an `enabled` field as enabled by default.
- For each remaining hook, do **not** attempt to interpret or evaluate hook `condition` expressions:
  - If the hook has no `condition` field, or it is null/empty, treat the hook as executable
  - If the hook defines a non-empty `condition`, skip the hook and leave condition evaluation to the HookExecutor implementation
- For each executable hook, output the following based on its `optional` flag:
  - **Optional hook** (`optional: true`):
    ```
    ## Extension Hooks

    **Optional Pre-Hook**: {extension}
    Command: `/{command}`
    Description: {description}

    Prompt: {prompt}
    To execute: `/{command}`
    ```
  - **Mandatory hook** (`optional: false`):
    ```
    ## Extension Hooks

    **Automatic Pre-Hook**: {extension}
    Executing: `/{command}`
    EXECUTE_COMMAND: {command}

    Wait for the result of the hook command before proceeding to the Outline.
    ```
    After emitting the block above you MUST actually invoke the hook and wait for it to finish before continuing. Run it the same way you would run the command yourself in this agent/session (the invocation may differ from the literal `{command}` id shown above, e.g. a skills-mode agent runs it as `/skill:speckit-...` or `$speckit-...`). Emitting the block alone does not run the hook.
- If no hooks are registered or `.specify/extensions.yml` does not exist, skip silently

## Outline

1. **Setup**: Run `{SCRIPT}` from repo root and parse JSON for FEATURE_SPEC, IMPL_PLAN, FEATURE_DIR, BRANCH. For single quotes in args like "I'm Groot", use escape syntax: e.g 'I'\''m Groot' (or double-quote if possible: "I'm Groot").

2. **Spec Gating Check (CRITICAL)**:
   - Read FEATURE_SPEC (`spec.md`).
   - Scan `spec.md` for any remaining `[NEEDS CLARIFICATION: ...]` markers or pending questions.
   - **Board Blocker Check**: Check `.specify/BOARD.md` (if it exists). If any ticket for this feature is listed under `## 🛑 Blocked & Awaiting Human Input (@human)` with status `BLOCKED`:
     - **HALT IMMEDIATELY**:
       ```text
       ⛔ HUMAN GATING BLOCKER: Pending Human Input in .specify/BOARD.md
       This feature has unresolved decisions or blockers assigned to @human:
       - [List blocker tickets from .specify/BOARD.md]

       You MUST resolve these decisions before generating an implementation plan.
       Review and sign off on the tickets in .specify/BOARD.md, then re-run /speckit-plan.
       ```
     - Stop execution immediately. Do not generate `plan.md`.
   - **If unresolved clarifications exist in spec.md**:
     - **HALT IMMEDIATELY**: Do NOT proceed to planning or generate `plan.md`.
     - Output an explicit gate error listing the unresolved questions:
       ```text
       ⛔ SPEC GATING ERROR: Unresolved Clarifications in spec.md
       The specification contains unresolved architectural forks or questions:
       - [List each unresolved question/marker]

       You MUST resolve these ambiguities before generating an implementation plan.
       Run `/speckit-clarify` to answer them interactively, or update `spec.md` directly.
       ```
     - Stop execution immediately. Do not generate `plan.md`, `research.md`, or contracts.
   - **If all clarifications are resolved**: Enforce **Gate 2 (Solution Design SSOT, Contract Lock & Living System Design Sync)** before proceeding to Step 3:
     - Locate `docs/design/<feature>-solution-design.md`. If missing, HALT and route back to `/speckit-clarify` to generate the Solution Design SSOT.
     - If `**Review Status**: Draft (Pending Human Review)`, PAUSE, present the link to `docs/design/<feature>-solution-design.md` (and any referenced `Status: DRAFT` files in `docs/contracts/`), and ask the user for explicit approval. Upon affirmative sign-off, update the Solution Design to `**Review Status**: Approved` and lock all referenced `docs/contracts/` files as **`Status: LOCKED (Human Approved)`** (read-only immutable law for all downstream steps and future features).
     - **Sync Central Living System Design (`docs/DESIGN.md` — Approved-Only)**: Immediately upon Gate 2 approval, create or surgically update `docs/DESIGN.md` (and ensure `README.md` links to `docs/DESIGN.md` if `README.md` exists and lacks a link):
       - **Pure-Design Invariant**: `docs/DESIGN.md` MUST contain purely architectural design — strictly forbid sprint schedules, task checklists, story points, or ticket status metadata.
       - **Diagram + Prose Parity**: Every Mermaid diagram in `docs/DESIGN.md` MUST be paired with a `Component & Flow Breakdown` prose section explaining each component/agent's responsibilities, inputs, outputs, and boundaries.
       - **Subsystem-Section Surgical Merge & Replace-Not-Append Invariant**: Organize `docs/DESIGN.md` using the canonical 6-subsystem skeleton below. Each feature MUST update *only* the subsystem sections it touches, preserve unrelated subsystem sections verbatim, and supersede obsolete subsystem prose in place (never append chronological feature deltas; per-feature history stays in `docs/design/<feature>-solution-design.md` and Git).
       - **Contract Immutability Preservation**: `docs/DESIGN.md` links to `docs/contracts/*.md` under `Locked Contracts Index` and MUST NEVER mutate or override any `Status: LOCKED` contract (breaking contract changes still require a human-approved `v2`).
       - **Canonical Inline Skeleton (used when initializing `docs/DESIGN.md`)**:
         ```markdown
         # System Design Reference (`docs/DESIGN.md`)

         > Living, Approved-Only architectural reference maintained at Gate 2 (`/speckit-plan`) and drift-checked at `/speckit-converge`. Pure architecture only — no sprint or task tracking.

         ## 1. System Overview
         ## 2. Core Pipelines & Subsystems
         ## 3. Component & Agent Catalog
         ## 4. Data & Storage
         ## 5. Locked Contracts Index (`docs/contracts/`)
         ## 6. Security & Invariants
         ```
     - Load all existing `Status: LOCKED` files in `docs/contracts/` as read-only invariants; never mutate a locked contract (breaking changes require a human-approved `v2`). Proceed to Step 3.

3. **Load context**:
   - Read FEATURE_SPEC, `/memory/constitution.md`, and `.specify/memory/learnings.md` (if present).
   - Run `specify architecture generate --visual` in the background if `.specify/memory/architecture/` is missing, stale, or needs visual/depth refresh; surface `.specify/reports/architecture.html` and any `[SHALLOW_PASS_THROUGH]` / `[PREMATURE_ABSTRACTION]` warnings directly to the user.
   - Consult relevant category files in `.specify/memory/architecture/`:
     - `overview.md` for system topology and tech stack conventions.
     - `domain-models.md` for existing entities and schemas to avoid duplication.
     - `dependencies.md` for coupling hotspots and blast-radius evaluation.
     - `traceability.md` for existing functional requirements and ticket mappings.
   - Load IMPL_PLAN template (already copied).

4. **Execute plan workflow**: Follow the structure in IMPL_PLAN template to:
   - Fill Technical Context
   - Fill Constitution Check section from constitution
   - Evaluate gates (ERROR if violations unjustified)
   - Phase 0: Generate research.md (resolve technical implementation and library choices; NOT product requirements)
   - Phase 1: Generate data-model.md, contracts/, quickstart.md
   - Re-evaluate Constitution Check post-design

## Mandatory Post-Execution Hooks

**You MUST complete this section before reporting completion to the user.**

Check if `.specify/extensions.yml` exists in the project root.
- If it does not exist, or no hooks are registered under `hooks.after_plan`, skip to the Completion Report.
- If it exists, read it and look for entries under the `hooks.after_plan` key.
- If the YAML cannot be parsed or is invalid, do not skip silently: tell the user that `.specify/extensions.yml` could not be read (include the parser error) and that no hooks were checked, including any mandatory (`optional: false`) hooks registered there, then halt immediately with a fatal error.
- Filter out hooks where `enabled` is explicitly `false`. Treat hooks without an `enabled` field as enabled by default.
- For each remaining hook, do **not** attempt to interpret or evaluate hook `condition` expressions:
  - If the hook has no `condition` field, or it is null/empty, treat the hook as executable
  - If the hook defines a non-empty `condition`, skip the hook and leave condition evaluation to the HookExecutor implementation
- For each executable hook, output the following based on its `optional` flag:
  - **Mandatory hook** (`optional: false`) — **You MUST emit `EXECUTE_COMMAND:` for each mandatory hook**:
    ```
    ## Extension Hooks

    **Automatic Hook**: {extension}
    Executing: `/{command}`
    EXECUTE_COMMAND: {command}
    ```
    After emitting the block above you MUST actually invoke the hook and wait for it to finish before continuing. Run it the same way you would run the command yourself in this agent/session (the invocation may differ from the literal `{command}` id shown above, e.g. a skills-mode agent runs it as `/skill:speckit-...` or `$speckit-...`). Emitting the block alone does not run the hook.
  - **Optional hook** (`optional: true`):
    ```
    ## Extension Hooks

    **Optional Hook**: {extension}
    Command: `/{command}`
    Description: {description}

    Prompt: {prompt}
    To execute: `/{command}`
    ```

## Completion Report

Command ends after Phase 1 design. Report branch, IMPL_PLAN path, and generated artifacts.

## Phases

### Phase 0: Outline & Research

1. **Extract technical unknowns and decisions from Technical Context** above:
   - For each technical choice or library → best practices & evaluation task
   - For each dependency or integration → architecture patterns task

2. **Generate and dispatch research agents**:

   ```text
   For each unknown in Technical Context:
     Task: "Research {unknown} for {feature context}"
   For each technology choice:
     Task: "Find best practices for {tech} in {domain}"
   ```

3. **Consolidate findings** in `research.md` using format:
   - Decision: [what was chosen]
   - Rationale: [why chosen]
   - Alternatives considered: [what else evaluated]

**Output**: research.md with all technical architecture and dependency decisions resolved

### Phase 1: Design & Contracts

**Prerequisites:** `research.md` complete

1. **Extract entities from feature spec** → `data-model.md`:
   - Entity name, fields, relationships
   - Validation rules from requirements
   - State transitions if applicable

2. **Divergent Interface Exploration ("Design It Twice") & 3-Condition ADR Gate**:
   - Grounded in John Ousterhout's *A Philosophy of Software Design* (modules should be deep: hiding large complexity behind simple, small interfaces).
   - **Smart Trigger**: Automatically run whenever the spec introduces or modifies public contracts, CLI commands, or $\ge 2$ subsystems (plus `--divergent` override). Spawn 3 context-insulated subagents when supported by the host harness, or run 3 sequential persona-isolated passes on single-agent harnesses:
     1. **Alpha — Minimal Interface**: Fewest entry points (1–3), lowest LOC, zero new deps, deep module seam.
     2. **Beta — Maximum Flexibility**: Pluggable strategies, configurable adapters, clean domain boundaries, strong DX.
     3. **Gamma — Default-Case Simplicity**: Zero-configuration ergonomics, offline/air-gap safe, intuitive defaults.
   - Perform a blind trade-off evaluation in `plan.md` under `## Architecture Alternatives & Design It Twice Analysis`.
   - **3-Condition ADR Gate**: Write `docs/adr/ADR-####-<feature>-interface-design.md` *only* if all 3 hold: (1) viable competing alternatives exist, (2) choice is irreversible/high-cost, and (3) trade-offs are divided; otherwise document rationale inline in `plan.md`.

3. **Define interface contracts** (if project has external interfaces) → `/contracts/`:
   - Identify what interfaces the project exposes to users or other systems (incorporating the synthesized "Design It Twice" decisions)
   - Document the contract format appropriate for the project type
   - Examples: public APIs for libraries, command schemas for CLI tools, endpoints for web services, grammars for parsers, UI contracts for applications
   - Skip if project is purely internal (build scripts, one-off tools, etc.)

4. **Create quickstart validation guide** → `quickstart.md`:
   - Document runnable validation scenarios that prove the feature works end-to-end
   - Include prerequisites, setup commands, test/run commands, and expected outcomes
   - Use links or references to contracts and data model details instead of duplicating them
   - Do not include full implementation code, model/service/controller bodies, migrations, or complete test suites
   - Keep this artifact as a validation/run guide; implementation details belong in `tasks.md` and the implementation phase

**Output**: data-model.md, /contracts/*, quickstart.md

### Central SDLC Board Synchronization

You **MUST** synchronize with the central project tracker `.specify/BOARD.md`:
- If `.specify/BOARD.md` exists:
  - Update the feature ticket in `## 🟡 Ready for Work`:
    ```markdown
    - [ ] **[{FEATURE_ID}]** {FEATURE_TITLE}
      - **Type**: `Feature`
      - **Stage**: `Tasks`
      - **Status**: `READY`
      - **Assignee**: `@agent-tasks`
      - **Feature Path**: `{FEATURE_DIR}`
      - **Tagged Artifacts**: `[{IMPL_PLAN}]({IMPL_PLAN})`, `[{FEATURE_SPEC}]({FEATURE_SPEC})`
      - **Blocked By**: `None`
      - **Action / Input Needed**: Ready for `__SPECKIT_COMMAND_TASKS__`.
    ```

## Key rules

- Use absolute paths for filesystem operations; use project-relative paths for references in documentation
- ERROR on gate failures or unresolved clarifications

## Done When

- [ ] Plan workflow executed and design artifacts generated
- [ ] Central SDLC board updated in `.specify/BOARD.md` (Stage updated to Tasks under `Ready for Work`)
- [ ] Extension hooks dispatched or skipped according to the rules in Mandatory Post-Execution Hooks above
- [ ] Completion reported to user with branch, plan path, and generated artifacts
