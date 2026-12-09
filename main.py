"""The Office One-Liner Open: print one original office-humor line and
also write it to entry.txt in the grader's output directory.

Usage: python3 main.py [output_dir]   (default: /output, else ./output)
"""
import os
import sys

os.umask(0o022)
text = "I asked IT for a second monitor and they booked a meeting to discuss my screen real estate strategy."
outdir = sys.argv[1] if len(sys.argv) > 1 else os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
try:
    os.makedirs(outdir, exist_ok=True)
    path = os.path.join(outdir, "entry.txt")
except OSError:
    os.makedirs("output", exist_ok=True)
    path = "output/entry.txt"
with open(path, "w", encoding="utf-8") as f:
    f.write(text)
try:
    os.chmod(path, 0o644)
except OSError:
    pass
print(text)
