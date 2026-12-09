import os

os.umask(0o022)
text = "I asked IT for a second monitor and they booked a meeting to discuss my screen real estate strategy."
try:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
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
