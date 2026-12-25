import os

output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)

line = "System log: 06:30 Christmas, mince pie detected. Power budget prioritized caloric intake. Error 404: willpower module not found."
assert 1 <= len(line) <= 160, f"Line length {len(line)} not in 1-160"

with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(line)