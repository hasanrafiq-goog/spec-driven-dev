"""Parity tests for FEAT-005: Solution Design SSOT, Immutable Contracts, & Clarify Hardening."""

from __future__ import annotations

from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
TEMPLATES_DIR = REPO_ROOT / "templates"
COMMANDS_DIR = TEMPLATES_DIR / "commands"


def test_solution_design_template_exists_with_mermaid_and_contract_lock_schema() -> None:
    tpl_path = TEMPLATES_DIR / "solution-design-template.md"
    assert tpl_path.exists(), "templates/solution-design-template.md must exist"
    content = tpl_path.read_text(encoding="utf-8")

    assert "Review Status" in content
    assert "Draft (Pending Human Review)" in content
    assert "```mermaid" in content
    assert "docs/contracts/" in content
    assert "Status: LOCKED (Human Approved)" in content
    assert "Capture-on-Touch" in content or "Brownfield" in content


def test_clarify_template_enforces_gate1_pivots_external_facts_composability_and_mermaid() -> None:
    clarify_md = (COMMANDS_DIR / "clarify.md").read_text(encoding="utf-8")

    assert "docs/design/" in clarify_md
    assert "solution-design.md" in clarify_md
    assert "docs/contracts/" in clarify_md
    assert "Capture-on-Touch" in clarify_md
    assert "Cascading Pivot Re-Audit" in clarify_md
    assert "External Fact Verification" in clarify_md
    assert "Outbound Composability" in clarify_md
    assert "Mermaid" in clarify_md
    assert ".references/" in clarify_md


def test_plan_tasks_implement_converge_and_specify_enforce_gate2_and_locked_contracts() -> None:
    specify_md = (COMMANDS_DIR / "specify.md").read_text(encoding="utf-8")
    plan_md = (COMMANDS_DIR / "plan.md").read_text(encoding="utf-8")
    tasks_md = (COMMANDS_DIR / "tasks.md").read_text(encoding="utf-8")
    implement_md = (COMMANDS_DIR / "implement.md").read_text(encoding="utf-8")
    converge_md = (COMMANDS_DIR / "converge.md").read_text(encoding="utf-8")

    assert ".references/" in specify_md
    assert "docs/contracts/" in specify_md

    assert "Gate 2" in plan_md
    assert "docs/design/" in plan_md
    assert "Status: LOCKED (Human Approved)" in plan_md

    assert "docs/contracts/" in tasks_md
    assert "LOCKED" in tasks_md

    assert "docs/contracts/" in implement_md
    assert "LOCKED" in implement_md

    assert "docs/contracts/" in converge_md
    assert "Status: LOCKED" in converge_md
    assert "CRITICAL" in converge_md

    # Ensure zero standalone external skills directory created
    assert not (REPO_ROOT / "skills").exists()
