from __future__ import annotations
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

def source_files() -> list[tuple[tuple[str, ...], str]]:
    entries = []
    for file in (ROOT / "src").rglob("*.py"):
        #recursively
        text = file.read_text(encoding="utf-8")
        relative = file.relative_to(ROOT)
        #src/physlab/core/vector2d.py
        parts = relative.parts
        #'core', 'vector2d.py'
        entries.append((parts, text))
    return entries


def find_violations(files: list[tuple[tuple[str, ...], str]], modules: tuple[str, ...]) -> list[str]:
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
    #__main__.py is excluded until P1-15 replaces it with TkApp().run()
    kept = [(parts, text) for parts, text in files if not (len(parts) > 3 and parts[2] == "ui" and parts[3] == "tk") and parts[-1] != "__main__.py"]
    result = find_violations(kept, ("tkinter",))        
    assert result == [], f"tkinter imported outside ui/tk: {result}"

                    
            


