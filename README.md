# 🚀 Spec-Driven Development Toolkit (`spec-driven-dev`)

> **Build with specifications, plan with architecture, and implement with autonomous coding agents.**

A modern toolkit designed to bring structured, repeatable **Spec-Driven Development (SDD)** to AI coding agents, with first-class native support for Google **Jetski**, **Antigravity**, **Claude Code**, **Cursor**, **GitHub Copilot**, and **Codex**.

---

## 💡 The Philosophy

> *"Specifications don't serve code — code serves specifications."*

Instead of raw prompts that lead to hallucination, context drift, and brittle hacks, `spec-driven-dev` inverts software development:

1. **The Specification is the Source of Truth**: Requirements, invariants, and acceptance criteria are written and tested first.
2. **Deterministic Gating**: Every phase (Constitution → Specification → Planning → Task Decomposition → Implementation → Convergence) is validated before code is produced.
3. **Autonomous Verification**: Agents don't guess when they're done—they verify against the spec until the system converges.

---

## ✨ Key Features & Capabilities

### 1. 🛡️ Deterministic Multi-Stage Gating Pipeline

Spec-Driven-DevKit eliminates AI hallucinations and context drift through an airtight, multi-stage gating process where every phase produces verified, reviewable markdown artifacts:

- **Phase 0 — Project Constitution (`/speckit-constitution`)**: Establish non-negotiable architectural boundaries, coding standards, typing requirements, and testing bars.
- **Phase 1 — Feature Specification (`/speckit-specify`)**: Generate crystal-clear PRDs, user stories, acceptance scenarios (Gherkin style), and measurable success criteria with Socratic boundary checking (zero premature guesswork).
- **Phase 1.5 — Socratic Clarification (`/speckit-clarify`)**: Proactively grills the design on architectural failure seams, edge cases, auth boundaries, race conditions, ubiquitous domain vocabulary (`GLOSSARY.md`), and durable Architectural Decision Records (`docs/adr/ADR-####.md`).
- **Phase 2 — Architectural Planning (`/speckit-plan`)**: Enforces hard **Spec Gating Checks** (strictly halts if ambiguities remain unresolved), designs technical architecture, data models, interface contracts (`contracts/`), and technical prerequisites.
- **Phase 2.5 — Requirements Checklists (`/speckit-checklist`)**: Generates custom requirements-quality verification checklists—acting as "unit tests for your requirements" before breaking work into tasks.
- **Phase 3 — Dependency Task Decomposition (`/speckit-tasks`)**: Slices features into vertical tracer-bullet tasks with explicit DAG dependency tags (`blocked_by: [T###]`) for multi-worktree parallel execution.
- **Phase 3.5 — Cross-Artifact Consistency Analysis (`/speckit-analyze`)**: Non-destructively audits `spec.md` ↔ `plan.md` ↔ `tasks.md` for gaps, orphan tasks, or contradictions before writing code.
- **Phase 4 — Test-Driven Implementation (`/speckit-implement`)**: Builds features incrementally with strict Red-Green-Refactor TDD loops, pre-mutation state safety guardrails (halts before destructive file/schema changes), and durable session checkpointing.
- **Phase 5 — Self-Healing Convergence (`/speckit-converge`)**: Conducts a Dual-Lens audit (Spec Traceability + Code Smells), builds a Bidirectional Traceability Matrix, and auto-appends any missing work as actionable tasks until 100% converged.
- **Diagnostic Engine — Root-Cause & Spec Evolution (`/speckit-debug`)**: Disciplined 4-phase root-cause loop (Understand → Hypothesize → Isolate → Output) with anti-shotgun debugging. Converts spec gaps into new living specs (Ramp B) while fast-patching shallow implementation typos (Ramp A).

### 2. 🤖 Universal Multi-Agent Native Support

One unified toolkit that adapts natively to your team's preferred AI coding assistant:

- **Google Jetski & Antigravity**: Native skills integration in `~/.gemini/skills/` with instant slash-command discovery in the chat UI.
- **Claude Code**: First-class native `.claude/` commands and `CLAUDE.md` instructions.
- **Cursor Agent**: Custom `.cursorrules` and workspace skills.
- **GitHub Copilot**: Tailored agent prompts in `.github/copilot-instructions.md`.
- **Windsurf, Codex, Kimi, Kilocode, Bob, & 20+ more**: Native adapters ensuring consistent project structure across diverse agent fleets.

### 3. 📂 Specification-as-Code Artifact Architecture

Every phase creates version-controlled, human-readable markdown artifacts under `specs/<feature>/`:

- `spec.md`: Functional requirements, user stories, acceptance criteria, and measurable business outcomes.
- `plan.md`: Architectural blueprint, technical choices, and implementation phases.
- `data-model.md`: Domain models, database schemas, and entity relationships.
- `contracts/`: Strict interface definitions (TypeScript interfaces, JSON Schema, OpenAPI, etc.).
- `tasks.md`: Actionable task list with dependencies and progress markers (`- [x]`).
- `quickstart.md`: Step-by-step validation and verification runbook.
- `checklists/`: Custom requirements-quality review checklists.

### 4. 🧠 Unified Architecture Memory & Knowledge Graph

Spec-Driven-DevKit maintains a continuously synchronized, category-based architectural memory in `.specify/memory/architecture/` that unifies technical code, functional PRDs, specifications, and issue tracking:

- **Multi-Language AST Analysis**: Automatically discovers API routes, handlers, database entities, domain models, and import graphs across Python, TypeScript/JavaScript, Go, Rust, Java, SQL, and Prisma.
- **Unified Functional & Work Traceability Matrix**: Connects functional PRDs (`docs/`), active Spec-Driven-DevKit feature specifications (`specs/**`), and JIRA tickets directly to their implementing code components, endpoints, and data models.
- **Modular Knowledge Categories**:
  - `overview.md`: System summary, detected tech stacks, directory conventions, and visual Mermaid system topology.
  - `api-surface.md`: Exhaustive catalog of exposed HTTP/RPC endpoints, CLI commands, and entrypoint handlers.
  - `domain-models.md`: Complete dictionary of database schemas, ORM models, Pydantic models, Zod schemas, and types.
  - `traceability.md`: Functional requirements (`FR-###`, `REQ-###`, `US-###`) and JIRA work tickets mapped to code.
  - `dependencies.md`: Inter-module dependency coupling, hotspots, blast-radius risk ratings, and Ousterhout **Deletion Test / Two-Adapter Rule** diagnostics.
  - `test-map.md`: Test suite architecture mapping source components to test coverage.
- **Offline Visual HTML Dashboard**: Run `specify architecture generate --visual` (invoked automatically by `/speckit-plan` and `/speckit-converge`) to emit a zero-CDN, air-gap resilient interactive SVG report at `.specify/reports/architecture.html` (plus `--strict` for CI depth gating).
- **Sub-Second Delta Refreshes**: Employs SHA-256 file-hash caching (`.specify/cache/architecture_cache.json`) to re-parse only changed files, keeping memory up to date in milliseconds (~100 ms).
- **Background SDD Integration**: `/speckit-plan` consults existing architecture models to avoid schema duplication, `/speckit-implement` delta-refreshes memory upon task completion, and `/speckit-converge` uses traceability to verify all requirements are implemented.

### 5. 🔌 Extensibility, Lifecycle Hooks & Community Catalog

- **Lifecycle Hook System**: Define custom pre- and post-execution hooks in `.specify/extensions.yml` (`before_plan`, `after_plan`, `before_implement`, `after_implement`, `before_converge`, etc.) to trigger custom linters, security scanners, or automated CI notifications.
- **Extensions & Bundles**: Discover, install, and author reusable Spec-Driven-DevKit extensions, presets, and workflows with `specify extension`, `specify preset`, and `specify bundle`.
- **Automation Workflows**: Script and execute multi-step agent workflows deterministically using `specify workflow`.

### 6. 🔬 Socratic Rigor, Mutation Safety & Session Continuity

- **Socratic Architectural Gating & Two-Gate Solution Design SSOT**: Eliminates premature guesswork via **Gate 1** (Socratic interview with **Cross-Feature Context Continuity** reading `docs/DESIGN.md`, locked contracts, and prior Confirmed Intent before Question #1, **Agentic Observability & Graph Visibility** probing, **Cascading Pivot Re-Audit**, **External Fact Verification**, and **Outbound Composability & Async Job** probing that auto-generates a scaled-depth, Mermaid-illustrated `docs/design/<feature>-solution-design.md` SSOT with **Diagram + Prose Parity**, optional **Agent & Tool Catalog**, `docs/contracts/` drafts, and a **Synced Artifacts Summary Table**) and **Gate 2** (interactive human sign-off at `/speckit-plan` locking the Solution Design and `docs/contracts/` as **`Status: LOCKED (Human Approved)`**). Major decisions are recorded as ADRs (`docs/adr/ADR-####.md` gated by the **3-Condition ADR Trigger**) and ubiquitous domain terms in `.specify/memory/GLOSSARY.md` (with `_Avoid_` negative synonym tags and monorepo `GLOSSARY-MAP.md`).
- **Central Living System Design Reference (`docs/DESIGN.md`)**: Maintained strictly as **Approved-Only**, pure architectural design (zero sprint/task/ticket noise), organized by stable subsystems with a **Replace-Not-Append Invariant**. Created/surgically merged at Gate 2 (`/speckit-plan`, linked from `README.md`) and drift-audited/refreshed at `/speckit-converge` without ever mutating `Status: LOCKED` contracts in `docs/contracts/`.
- **Immutable Cross-Feature Contracts & Brownfield Capture-on-Touch**: Finalized public contracts (REST APIs, data/config/event schemas, CLI/MCP, agent seams) live in Git-tracked `docs/contracts/` as read-only immutable law across all future features (`A002+`). On brownfield repos, existing interfaces are captured incrementally on touch from `.specify/memory/architecture/api-surface.md` and enforced via a `CRITICAL` `git diff` lock check in `/speckit-converge`.
- **Standardized `.references/` Intake, Auto-`.gitignore` & Multi-OS `uv.lock` Hygiene**: External reference repos in git-ignored `.references/` are excluded from AST indexing; Mode C spikes and `/speckit-implement` idempotently auto-ignore `specs/*/spikes/` and `.specify/prototypes/`; and Python `uv.lock` repos missing `tool.uv.required-environments` emit a non-blocking multi-OS `WARNING` with a ready-to-apply snippet.
- **Hard Spec Gating**: `/speckit-plan` strictly refuses to generate technical plans if unresolved ambiguities or clarification markers remain in `spec.md`.
- **Vertical Tracer-Bullet DAGs & Anti-Mocking Dogma**: Slices features into thin, end-to-end testable slices (Task 1 delivers a working walking skeleton) with strict boundary-only mocking (zero internal collaborator mocks) and the **Test Change Rule**.
- **Pre-Mutation State Safety Gates**: Enforces strict confirmation checks before destructive operations (file deletions, schema migrations, public API contract breaks).
- **Strict Red-Green-Refactor Rhythm**: Verifies that tests actually fail before implementation code is written, eliminating false-positive test suites.
- **Durable Session Checkpointing**: Automatically tracks in-progress features, active phases, and completed task IDs in `.specify/session-checkpoint.json` across IDE/window restarts.
- **Dual-Lens Merge-Base Convergence & Auto-Learnings**: Evaluates diffs strictly against `git merge-base origin/main HEAD` (never blocking on pre-existing legacy debt), and runs an automated post-convergence retrospective appending verified friction rules to `.specify/memory/learnings.md`.

### 7. 🎯 Advanced Engineering Workflows

- **Zero-Command Fog-of-War Ambiguity Engine**: Tracks fuzzy requirements, unknown trade-offs, and architectural spikes directly on `.specify/BOARD.md` (`## 🌫️ Fog of War`). Resolves them natively inside `/speckit-clarify` via 4 dedicated modes:
  1. *Socratic Grilling* (interactive deep dialogue with the user)
  2. *AFK Research Subagent* (autonomous multi-source codebase/web investigation with ADR synthesis)
  3. *Throwaway Browser / Scratchpad Prototype Spike* (zero-dependency HTML/JS UX prototypes in `.specify/prototypes/` or isolated spikes with zero Git pollution)
  4. *Async Questionnaire Escape Hatch* (`--async` / `pass` offloads unresolved stakeholder forks to `QUESTIONNAIRE.md` + `@human` board card)
  Items automatically promote from `UNCERTAIN` to `READY FOR PLAN` once clarified.
- **Divergent Interface Exploration ("Design It Twice")**: Grounded in Ousterhout's *A Philosophy of Software Design*, `/speckit-plan` smart-triggers 3 competing interface designs (*Minimal Interface*, *Maximum Flexibility*, *Default-Case Simplicity*) using context-insulated subagents (with sequential single-turn fallback) and blind trade-off evaluation before freezing public contracts.
- **High-Seam Behavioral Testing**: Acceptance scenarios and user stories specify public module seams without brittle coupling to volatile internal file paths.
- **3-Phase Expand–Contract Refactoring**: Wide interface refactors in `/speckit-tasks` and `/speckit-implement` are strictly sequenced into *Phase A (Expand: add new interface)* $\rightarrow$ *Phase B (Migrate: incremental caller migration $\le$ 3 files per task)* $\rightarrow$ *Phase C (Contract: deprecate and remove legacy shims)*, keeping CI green at every step.
- **Root-Cause Diagnostic & Bug Evolution (`/speckit-debug`)**: Replaces speculative "shotgun debugging" with a 4-phase loop (*Understand* $\rightarrow$ *Hypothesize* $\rightarrow$ *Isolate* $\rightarrow$ *Output*) and an anti-shotgun rule requiring a reproducible test before editing code. Specification gaps automatically take **Ramp B** to seed a new living spec (`specs/FIX-###/spec.md`) with failing assertions as Acceptance Criteria; shallow typos take **Ramp A** for atomic Red-Green-Refactor ($\le$ 3 files).
- **Jira-Grade Local Board & Idempotent `specify board sync`**: `.specify/BOARD.md` acts as the local-canonical multi-feature ledger with a strict **No-Overwrite / No-Truncation Invariant** across all historical features. Teams can select `local`, `github`, or `jira` during `specify init --board` (or on first-run `/speckit-specify`); `specify board sync` mirrors state idempotently via `External-Ref` and buffers offline updates in `.specify/board-sync-queue.json`.

---

## ⚡ Quickstart

### 1. Prerequisites

- **Python 3.11+**
- **[uv](https://docs.astral.sh/uv/)** package manager

### 2. Install the CLI

Install the tool globally using `uv`:

```bash
uv tool install git+https://github.com/hasanrafiq-goog/spec-driven-dev.git
```

### 3. Initialize in Any Project Directory

Navigate to your project (or an empty folder) and initialize it for your agent:

```bash
# For Google Jetski / Antigravity:
specify init . --integration jetski

# For Claude Code:
specify init . --integration claude

# For Cursor Agent:
specify init . --integration cursor-agent
```

> **Note for Jetski Users**: When initializing with `--integration jetski`, all `/speckit-*` slash commands are automatically linked into `~/.gemini/skills/` so they appear immediately in your chat UI!

---

## 🔄 The SDD Agent Workflow

Run each phase in your agent chat, reviewing outputs along the way:

```text
/speckit-constitution Create principles focused on clean architecture, strict typing, and 100% test coverage.
/speckit-specify Build an asynchronous API health monitoring tool with a live terminal TUI and desktop alerts.
/speckit-clarify
/speckit-plan Use Python 3.12, asyncio, httpx, and Rich for live terminal rendering.
/speckit-tasks
/speckit-implement
/speckit-converge
```

### Slash Commands Reference

| Slash Command | Stage | Purpose |
| :--- | :---: | :--- |
| **`/speckit-code-analyze`** | Audit | Deep architectural analysis: extracts AST delta-cache (~100ms), maps functional PRDs/JIRA tickets to code, and populates `.specify/memory/architecture/`. |
| **`/speckit-constitution`** | 0 | Sets non-negotiable project quality bars, tech stack boundaries, and living engineering rules. |
| **`/speckit-specify`** | 1 | Generates functional specifications (PRDs, user stories, acceptance criteria) with Socratic boundary gating. |
| **`/speckit-clarify`** | 1.5 | Socratic grilling: probes architectural failure seams, 3 resolution modes (Grilling, AFK Research, Spike), and auto-promotes Fog-of-War items. |
| **`/speckit-plan`** | 2 | Evaluates 3 competing interfaces ("Design It Twice"), records ADRs, and designs data models with strict Spec Gating. |
| **`/speckit-checklist`** | 2.5 | Generates requirements-quality verification checklists. |
| **`/speckit-tasks`** | 3 | Slices features into vertical tracer-bullet tasks, enforces 3-phase Expand–Contract refactoring, and hooks into issue trackers. |
| **`/speckit-analyze`** | 3.5 | Cross-checks consistency between the spec, plan, and tasks to detect gaps before writing code. |
| **`/speckit-implement`** | 4 | Executes tasks incrementally with strict Red-Green-Refactor TDD, Pre-Mutation State Safety Gates, and live tracker transitions. |
| **`/speckit-converge`** | 5 | Self-healing Dual-Lens audit (Spec Traceability + Code Smells) that auto-appends missing tasks until "Converged" and closes epics. |
| **`/speckit-debug`** | Diagnostic | Disciplined root-cause isolation (Understand → Hypothesize → Isolate) with anti-shotgun rule; seeds Ramp B living specs or fast-patches via Ramp A. |

### 📊 Central SDLC Board & Work Tracker (`.specify/BOARD.md`)

Spec-Driven-DevKit automatically maintains a centralized, git-tracked Kanban board at `.specify/BOARD.md` across all SDLC stages—no manual tracking or extra commands required:

- **Full Lifecycle Visibility**: Managers and developers can open `.specify/BOARD.md` at any time to inspect macro feature stages and micro task progress across the entire repository.
- **Fog of War Tracking (`## 🌫️ Fog of War`)**: Captures raw initiatives, ambiguous requirements, and architectural spikes before formal specification, preventing premature commitment.
- **First-Class Human-in-the-Loop (`Assignee: @human`)**: When an agent hits an architectural fork, security boundary, or roadblock (in `/speckit-clarify` or `/speckit-implement`), it routes a ticket directly to `## 🛑 Blocked & Awaiting Human Input (@human)` with tagged file lines and context. Downstream commands like `/speckit-plan` automatically gate and wait until human sign-off is resolved.
- **Multi-Agent & Swarm Coordination**: Commands automatically move items between `Fog of War` $\rightarrow$ `Backlog & Clarification Needed` $\rightarrow$ `Ready for Work` $\rightarrow$ `In Progress` $\rightarrow$ `Done & Converged`, preserving DAG dependencies (`Blocked By: [IDs]`) and clear assignees (`@agent-implement`, `@human`).

---

## 🎯 Common User Journeys (CUJs)

### Journey 1: Greenfield Project (Starting from Scratch)

When starting a brand-new project—either from an idea or pre-existing product documentation:

1. **Initialize the workspace**:

   ```bash
   specify init . --integration jetski
   ```

2. **Establish the project constitution**:
   Define non-negotiable tech stack choices, code style, testing bar, and architecture constraints:

   ```text
   /speckit-constitution We build a Next.js 15 app with React Server Components, TypeScript strict mode, Tailwind CSS, and Vitest for testing. All API endpoints must validate input with Zod.
   ```

3. **Ingest requirements or draft the spec**:
   If you have pre-existing PRDs, design documents, or notes, reference or paste them directly:

   ```text
   /speckit-specify Build the MVP described in docs/prd.md with user registration, team workspaces, and role-based permissions.
   ```

4. **Socratic grilling and disambiguation**:

   ```text
   /speckit-clarify
   ```

   The agent conducts a deep Socratic interview on critical failure seams, edge cases, auth boundaries, race conditions, domain vocabulary (`GLOSSARY.md`), and records settled architectural forks in `docs/adr/`.

5. **Generate architecture & validate requirements**:

   ```text
   /speckit-plan
   /speckit-checklist
   ```

   `/speckit-plan` designs the system architecture, dependencies, and data schemas. `/speckit-checklist` generates requirements-quality checklists ("unit tests for your requirements") verifying completeness, testability, and edge cases before task breakdown.

6. **Decompose tasks & audit consistency**:

   ```text
   /speckit-tasks
   /speckit-analyze
   ```

   `/speckit-tasks` generates a dependency-ordered task graph. `/speckit-analyze` acts as a quality gate, non-destructively verifying cross-artifact consistency across `spec.md`, `plan.md`, and `tasks.md` to catch coverage gaps or orphaned requirements before writing code.

7. **Implement and converge**:

   ```text
   /speckit-implement
   /speckit-converge
   ```

   The agent builds the project step-by-step with automated tests until the implementation satisfies every acceptance criterion.

---

### Journey 2: Brownfield Project (Existing Codebase Enhancements & Bug Fixes)

When adding a feature or fixing a bug in an existing repository:

1. **Bootstrap Spec-Driven-DevKit into the repo**:

   ```bash
   specify init . --integration jetski
   ```

2. **Map existing codebase architecture & functional documents**:
   Audit the repository to generate the system topology, routes, schemas, and PRD/ticket traceability:

   ```text
   /speckit-code-analyze docs/prd
   ```

   *(Or run `specify architecture generate` via CLI).*

3. **Capture existing repository norms in the constitution**:

   ```text
   /speckit-constitution Align with our existing patterns in src/: FastAPI, SQLAlchemy 2.0, pytest, and 90%+ branch coverage.
   ```

4. **Specify the enhancement or fix**:

   ```text
   /speckit-specify Fix issue where expired JWT refresh tokens cause a 500 error instead of a 401 Unauthorized response in /auth/refresh.
   ```

5. **Clarify boundary impact & backward compatibility**:

   ```text
   /speckit-clarify
   ```

   The agent probes regression risks, token validation edge cases, and client error contracts against the existing codebase before architectural planning.

6. **Plan with codebase context**:

   ```text
   /speckit-plan
   ```

   The agent inspects existing models, database migrations, and routers to design a surgical change that avoids regressions.

7. **Execute and verify**:

   ```text
   /speckit-tasks
   /speckit-analyze
   /speckit-implement
   /speckit-converge
   ```

   The agent breaks work into tasks, audits cross-artifact consistency with `/speckit-analyze`, implements regression tests first, applies the fix, and runs your test suite to ensure green CI.

---

### Journey 3: Mid-Flight Spec Evolution (Handling Missed Requirements)

When you discover mid-way (or after converging) that a requirement was missed or changed:

1. **Update the Spec in-place (do not edit code directly)**:

   ```text
   /speckit-specify We also need a 15-minute expiration window on password reset links and an audit log event written on reset.
   ```

   The agent updates `specs/<feature>/spec.md` with the new requirements without erasing prior context.

2. **Clarify delta impact & resolve contradictions**:

   ```text
   /speckit-clarify
   ```

   The agent checks for conflicts between new and existing requirements (e.g., expiration policies for active links, audit logging failure modes) and settles tradeoffs before altering the plan.

3. **Update the plan & append new tasks**:

   ```text
   /speckit-plan
   /speckit-tasks
   ```

   The agent preserves completed tasks (`- [x]`) and appends only the new tasks needed for the requirement change.

4. **Implement remaining work**:

   ```text
   /speckit-implement
   /speckit-converge
   ```

   The agent executes the newly added unchecked tasks and brings the codebase back into full convergence with the updated spec.

---

### Journey 4: Safe Architectural Refactoring

When restructuring complex legacy code without altering business behavior:

1. **Create a characterization spec**:

   ```text
   /speckit-specify Refactor legacy billing calculation service in src/services/billing.py into a modular strategy pattern without changing any existing calculation outputs or API responses.
   ```

2. **Socratic grilling on invariants & compatibility**:

   ```text
   /speckit-clarify
   ```

   The agent interrogates critical refactoring seams: public API backward compatibility, performance benchmarks, concurrency safety, and zero-downtime cutover strategies.

3. **Design target architecture, interface options & refactor phases**:

   ```text
   /speckit-plan
   ```

   Evaluates 3 competing interfaces ("Design It Twice") and structures the refactor into Expand–Contract phases.

4. **Decompose into 3-phase Expand–Contract tasks**:

   ```text
   /speckit-tasks
   /speckit-implement
   /speckit-converge
   ```

   The agent creates comprehensive characterization tests first, executes Phase A (Expand: new interface), Phase B (Migrate: callers $\le$ 3 files per task), and Phase C (Contract: cleanup), verifying green tests at every step.

---

### Journey 5: Root-Cause Debugging & Bug Evolution (`/speckit-debug`)

When encountering unexpected defects, regressions, or production incidents:

1. **Invoke the disciplined diagnostic loop**:

   ```text
   /speckit-debug Authentication tokens intermittently fail validation with a KeyError in verify_session()
   ```

2. **Understand, Hypothesize & Isolate**:
   The agent builds a minimal reproduction script/test, generates 2–3 falsifiable hypotheses, tests them with targeted assertions without mutating business code, and outputs a structured Diagnostic Bundle to `specs/incidents/BUG-###.md`.

3. **Dual-Exit Routing**:
   - **Ramp A (Implementation Defect — Escape Valve)**: If the existing spec was already 100% accurate and the issue is a shallow code typo, the agent commits the regression test, applies an atomic fix ($\le$ 3 files), and verifies the suite.
   - **Ramp B (Specification Gap — Primary Flow)**: If the bug reveals a missing requirement, ambiguous boundary, or unhandled edge case, `/speckit-debug` seeds a new living feature spec (`specs/FIX-001-session-token-key-error/spec.md`) with failing reproduction assertions automatically populated as Acceptance Criteria.

4. **Clarify boundary impact & error contracts**:

   ```text
   /speckit-clarify
   ```

   The agent probes regression risks, token validation edge cases, and client error contracts against the existing codebase before architectural planning.

5. **Plan the surgical fix**:

   ```text
   /speckit-plan
   ```

   The agent evaluates competing interface options ("Design It Twice") and plans the fix with backward-compatibility guarantees.

6. **Decompose into tracer-bullet tasks**:

   ```text
   /speckit-tasks
   /speckit-analyze
   ```

   The agent creates dependency-ordered tasks with regression tests first, followed by cross-artifact consistency auditing.

7. **Implement and converge**:

   ```text
   /speckit-implement
   /speckit-converge
   ```

   The agent executes the regression test (Red), implements the fix (Green), refactors, and runs the Dual-Lens convergence audit to ensure the defect is permanently eliminated with zero spec drift.

---

## 📁 Repository Structure

When initialized, projects store version-controlled artifacts in `.specify/`:

```text
my-project/
├── .specify/
│   ├── memory/
│   │   └── constitution.md     # Project principles & core guidelines
│   ├── templates/              # Standard templates for specs, plans, and tasks
│   └── workflows/              # Pipeline definitions
├── specs/                      # Feature specifications & plans
│   └── 001-my-feature/
│       ├── spec.md             # Functional requirements
│       ├── plan.md             # Architecture & technical design
│       ├── data-model.md       # Entity models
│       ├── contracts/          # Interface schemas (JSON Schema, OpenAPI, etc.)
│       ├── tasks.md            # Actionable implementation tasks
│       └── quickstart.md       # End-to-end verification runbook
└── src/                        # Your application source code
```

---

## 🛠️ CLI Utilities Reference

The `specify` CLI provides a complete set of command-line tools for managing projects, extensions, agent integrations, and workflows:

### 1. Project Initialization & Diagnostics

```bash
# Check environment health, installed dependencies, and tool prerequisites
specify check

# Initialize Spec-Driven-DevKit in the current directory for a specific agent
specify init . --integration jetski
specify init . --integration claude

# Display CLI version, architecture, and environment details
specify version
```

### 2. Extension & Community Catalog Management

Extend your Spec-Driven Development workflow with community-contributed extensions and review tools:

```bash
# List all currently installed extensions
specify extension list

# Search for available extensions in the official catalog
specify extension search security

# Install an extension from the catalog
specify extension add bug

# View detailed metadata for an extension
specify extension info bug

# Remove an extension
specify extension remove bug
```

### 3. Workflow Automation & Execution

Script and orchestrate multi-step autonomous pipelines deterministically:

```bash
# List all registered workflows
specify workflow list

# Inspect workflow step graph and execution DAG
specify workflow info feature-pipeline

# Execute an automation workflow
specify workflow run feature-pipeline
```

### 4. Presets, Bundles & Artifact Introspection

```bash
# Discover pre-configured rule presets
specify preset list

# Discover and install curated multi-extension bundles
specify bundle list

# Introspect registered commands, templates, scripts, and lifecycle hooks
specify artifact list
```

### 5. In-Place Self Upgrades

```bash
# Check for newer releases and preview upgrade changes
specify self check

# Upgrade specify-cli in place to the latest release
specify self upgrade
```

### 6. Session Continuity & Checkpoint Management

Resume in-progress features across fresh IDE windows or agent restarts:

```bash
# Display active feature checkpoint, current phase, and completed tasks
specify session status

# Record or update an active session checkpoint
specify session checkpoint --feature "user-auth" --phase implement --task-done T001

# Clear the current session checkpoint
specify session checkpoint --clear
```

---

## 🛡️ Shadow SDD: Non-Polluting Spec-Driven Development

Working in a shared enterprise repository where committing agent-specific scaffolding (`.specify/`) is restricted?

Spec-Driven-DevKit supports **Shadow SDD**, letting you leverage full AST delta-caching, Socratic gating, and task DAGs locally while keeping your upstream git tree and PR diffs completely clean:

```bash
# Keep all Spec-Driven-DevKit scaffolding local to your checkout
cat << 'EOF' >> .git/info/exclude
.specify/
specs/
EOF
```

Read the full [Shadow SDD Guide](docs/shadow-sdd.md) for out-of-tree targeting via `SPECIFY_INIT_DIR` and PR-ready traceability exports.

---

## 📄 License

MIT License.
