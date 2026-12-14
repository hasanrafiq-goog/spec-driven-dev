"""Regression & parity tests for FEAT-006: Living System Design Reference & Field Hardening."""

from __future__ import annotations

from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
TEMPLATES_DIR = REPO_ROOT / "templates"
COMMANDS_DIR = TEMPLATES_DIR / "commands"


def test_living_design_plan_inline_skeleton_and_gate2_rules() -> None:
    """US1: plan.md embeds inline docs/DESIGN.md skeleton, Gate 2 Approved-Only merge, Replace-Not-Append, Pure-Design, and README link."""
    plan_md = (COMMANDS_DIR / "plan.md").read_text(encoding="utf-8")

    assert "docs/DESIGN.md" in plan_md
    assert "Approved-Only" in plan_md
    assert "Replace-Not-Append" in plan_md
    assert "Pure-Design" in plan_md
    assert "README.md" in plan_md
    # Canonical 6 subsystem sections inline
    assert "System Overview" in plan_md
    assert "Core Pipelines" in plan_md
    assert "Component & Agent Catalog" in plan_md
    assert "Data & Storage" in plan_md
    assert "Locked Contracts Index" in plan_md
    assert "Security & Invariants" in plan_md


def test_living_design_converge_drift_audit_and_refresh() -> None:
    """US1: converge.md audits and refreshes docs/DESIGN.md against implemented code without mutating LOCKED contracts."""
    converge_md = (COMMANDS_DIR / "converge.md").read_text(encoding="utf-8")

    assert "docs/DESIGN.md" in converge_md
    assert "Replace-Not-Append" in converge_md
    assert "Pure-Design" in converge_md
    assert "Diagram + Prose Parity" in converge_md
    assert "Status: LOCKED" in converge_md


def test_diagram_prose_parity_and_optional_agent_catalog() -> None:
    """US2: solution-design-template.md enforces Diagram + Prose Parity and optional Agent & Tool Catalog."""
    tpl = (TEMPLATES_DIR / "solution-design-template.md").read_text(encoding="utf-8")

    assert "Diagram + Prose Parity" in tpl
    assert "Component & Flow Breakdown" in tpl
    assert "Agent & Tool Catalog (Implementation Hints)" in tpl
    assert "output_schema" in tpl


def test_clarify_cross_feature_continuity_observability_and_synced_table() -> None:
    """US3: clarify.md loads docs/DESIGN.md & prior Confirmed Intent before Q1, probes agentic observability, and emits Synced Artifacts Table."""
    clarify_md = (COMMANDS_DIR / "clarify.md").read_text(encoding="utf-8")

    # Cross-feature context continuity & Approved-Only guard
    assert "Cross-Feature Context Continuity" in clarify_md
    assert "docs/DESIGN.md" in clarify_md
    assert "Confirmed Intent" in clarify_md
    assert "Approved-Only" in clarify_md

    # Agentic graph & trace observability probe
    assert "Agentic Observability & Graph Visibility" in clarify_md

    # Diagram + Prose Parity reminder
    assert "Diagram + Prose Parity" in clarify_md

    # Synced Artifacts Summary Table
    assert "Synced Artifacts" in clarify_md


def test_auto_gitignore_hygiene_for_spikes_and_prototypes() -> None:
    """US4: clarify.md (Mode C) and implement.md (Step 4) idempotently auto-ignore specs/*/spikes/ and .specify/prototypes/."""
    clarify_md = (COMMANDS_DIR / "clarify.md").read_text(encoding="utf-8")
    implement_md = (COMMANDS_DIR / "implement.md").read_text(encoding="utf-8")

    for content in (clarify_md, implement_md):
        assert "specs/*/spikes/" in content
        assert ".specify/prototypes/" in content
        assert ".gitignore" in content

    # Advisory warning for out-of-band spike outputs (never silently ignoring arbitrary project dirs)
    assert "advisory warning" in clarify_md.lower()


def test_multi_os_uv_lock_non_blocking_warning() -> None:
    """US5: implement.md and converge.md emit non-blocking WARNING + tool.uv.required-environments snippet for uv.lock repos."""
    implement_md = (COMMANDS_DIR / "implement.md").read_text(encoding="utf-8")
    converge_md = (COMMANDS_DIR / "converge.md").read_text(encoding="utf-8")

    for content in (implement_md, converge_md):
        assert "uv.lock" in content
        assert "tool.uv.required-environments" in content
        assert "WARNING" in content
        assert "non-blocking" in content.lower()
        assert "Skip silently" in content


def test_readme_documents_living_design_and_field_hardening() -> None:
    """Polish: README.md documents docs/DESIGN.md Living System Design and field hardening capabilities."""
    readme = (REPO_ROOT / "README.md").read_text(encoding="utf-8")

    assert "docs/DESIGN.md" in readme
    assert "Diagram + Prose Parity" in readme
    assert "Cross-Feature Context Continuity" in readme


def test_zero_new_bundled_templates_and_zero_external_skills() -> None:
    """FR-011 negative guard: zero new bundled template files in templates/ and no standalone skills/ directory."""
    assert not (REPO_ROOT / "skills").exists()
    assert not (TEMPLATES_DIR / "living-design-template.md").exists()
