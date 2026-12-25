from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def source_files() -> list[tuple[tuple[str, ...], str]]:
    entries = []
    for file in (ROOT / "src").rglob("*.py"):
        # recursively
        text = file.read_text(encoding="utf-8")
        relative = file.relative_to(ROOT)
        # src/physlab/core/vector2d.py
        parts = relative.parts
        #'core', 'vector2d.py'
        entries.append((parts, text))
    return entries


def find_violations(
    files: list[tuple[tuple[str, ...], str]], modules: tuple[str, ...]
) -> list[str]:
    # from physlab import ui still gets through
    violations = []

    for parts, text in files:
        path = "/".join(parts)
        for line in text.splitlines():
            line = line.strip()
            for module in modules:
                if line.startswith((f"import {module}", f"from {module}")):
                    if path not in violations:
                        violations.append(path)
    return violations


def test_tkinter_only_in_ui_tk() -> None:
    files = source_files()
    # __main__.py is excluded until P1-15 replaces it with TkApp().run()
    kept = [
        (parts, text)
        for parts, text in files
        if not (len(parts) > 3 and parts[2] == "ui" and parts[3] == "tk")
        and parts[-1] != "__main__.py"
    ]
    result = find_violations(kept, ("tkinter",))
    assert result == [], f"tkinter imported outside ui/tk: {result}"


def test_non_ui_files() -> None:
    files = source_files()

    non_ui_files = [
        (parts, text) for parts, text in files if parts[2] in ("core", "physics", "sim")
    ]
    result = find_violations(non_ui_files, ("physlab.ui",))
    assert result == [], f"core, physics or sim imports ui: {result}"


def test_core_imports() -> None:
    files = source_files()

    core_files = [(parts, text) for parts, text in files if parts[2] == "core"]
    result = find_violations(core_files, ("physlab.physics", "physlab.sim"))
    assert result == [], f"core imports physics or sim: {result}"


def test_physics_imports() -> None:
    files = source_files()

    physics_files = [(parts, text) for parts, text in files if parts[2] == "physics"]
    result = find_violations(physics_files, ("physlab.sim",))
    assert result == [], f"physics imports sim: {result}"
