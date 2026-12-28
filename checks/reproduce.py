"""Validate the release and reproduce both independent enumeration logs."""
from pathlib import Path
import difflib
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]


def run(name, *args, reference=None):
    print("Running", name, *args, flush=True)
    command = [sys.executable, "-I", "-B", "-S", "-X", "utf8", "checks/" + name, *args]
    p = subprocess.run(command, cwd=ROOT, stdout=subprocess.PIPE,
                       encoding="utf-8", check=True)
    print(p.stdout, end="", flush=True)
    if reference:
        expected = (ROOT / "checks" / reference).read_text(encoding="utf-8")
        if p.stdout.splitlines() != expected.splitlines():
            diff = difflib.unified_diff(expected.splitlines(), p.stdout.splitlines(),
                                        fromfile=reference, tofile=name, lineterm="")
            raise SystemExit("\n".join(diff))


if __name__ == "__main__":
    run("integrity.py")
    run("verify.py", "--extended", reference="checks.txt")
    run("enumerate.py", "36", "--through", "--bounds", reference="bounds.txt")
    run("enumerate.py", "36", "--through", reference="integral.tsv")
    print("PASS. All recorded outputs match.")
