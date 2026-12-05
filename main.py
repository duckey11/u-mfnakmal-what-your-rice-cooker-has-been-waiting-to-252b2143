# makefun anchor: drand round 34561527
# anchor sha: 0f995c58aa1c2aa02c4b53a44126ffe1d53ca005
import os

LINE = "For eight years you've knocked my lid twice before opening it, as if I were a door, and I have never once answered."

out_dir = os.environ.get("OUTPUT_DIR", "/output")
out_path = os.path.join(out_dir, "entry.txt")
os.makedirs(out_dir, exist_ok=True)
with open(out_path, "w", encoding="utf-8", newline="\n") as f:
    f.write(LINE + "\n")
os.chmod(out_path, 0o644)
