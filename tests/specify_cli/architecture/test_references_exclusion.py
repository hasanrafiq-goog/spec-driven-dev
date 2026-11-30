"""Tests asserting `.references/` is explicitly excluded from ArchitectureEngine."""

from __future__ import annotations

from pathlib import Path

from specify_cli.architecture._operation_generate import (
    ArchitectureGenerateRequest,
    run_architecture_generate,
)
from specify_cli.architecture.engine import IGNORED_DIRS


def test_references_dir_is_explicitly_in_ignored_dirs() -> None:
    assert ".references" in IGNORED_DIRS


def test_references_files_excluded_from_indexing_and_depth_diagnostics(
    tmp_path: Path,
) -> None:
    src = tmp_path / "src"
    src.mkdir()
    (src / "app.py").write_text("def main() -> int:\n    return 0\n", encoding="utf-8")

    ref_pkg = tmp_path / ".references" / "external-repo"
    ref_pkg.mkdir(parents=True)
    (ref_pkg / "shallow_third_party.py").write_text(
        '''from abc import ABC, abstractmethod


class ThirdPartySingleAdapter(ABC):
    @abstractmethod
    def run(self) -> None:
        ...


class ThirdPartyShallowProxy:
    def __init__(self, inner):
        self._inner = inner

    def execute(self, item):
        return self._inner.execute(item)
''',
        encoding="utf-8",
    )

    res = run_architecture_generate(
        ArchitectureGenerateRequest(project_path=tmp_path, strict=True)
    )
    assert res.success is True
    assert res.summary is not None
    assert res.summary.total_files == 1
    assert [d for d in res.summary.diagnostics if not d.suppressed] == []
