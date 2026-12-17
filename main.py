import os
from pathlib import Path

# Revised: name the job, translate it into doors and keys grandma knows,
# and land the laugh on the sticky-note passwords she would scold anyone for.
LINE = (
    "Grandma, I do cybersecurity: I lock a company's doors, hide its keys, "
    "and scold grown adults for writing passwords on sticky notes."
)

def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
