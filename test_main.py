# SPDX-License-Identifier: MIT
# ponytail: counts lines via the repo copy of main.py; upgrade to a package import if tests move.
import importlib.util
import pathlib
import subprocess
import sys

REPO = pathlib.Path(__file__).resolve().parent
OUT = pathlib.Path("/output/entry.txt")

def load_text():
    spec = importlib.util.spec_from_file_location("main_mod", REPO / "main.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.TEXT

def test_gate():
    text = load_text()
    assert 1 <= len(text) <= 200, len(text)
    assert text.strip()
    assert "\n" not in text
    assert "\r" not in text

def test_exact_survivor():
    text = load_text()
    assert text.endswith("evidence.")
    assert "3:17" in text and "radiator" in text and "left sock" in text

if __name__ == "__main__":
    test_gate()
    test_exact_survivor()
    # clean run same invocation read-back
    OUT.parent.mkdir(parents=True, exist_ok=True)
    if OUT.exists():
        OUT.unlink()
    r = subprocess.run([sys.executable, str(REPO / "main.py")], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    got = OUT.read_text(encoding="utf-8")
    assert got == load_text(), (got, load_text())
    assert 1 <= len(got) <= 200 and "\n" not in got and got.strip()
    print("OK", len(got), got)
