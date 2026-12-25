import os

output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)

line = "House rule: the last mince pie goes to whoever woke first this Christmas morning. I have been awake since 2019. Sorry."
assert 1 <= len(line) <= 160, f"Line length {len(line)} not in 1-160"

with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(line)