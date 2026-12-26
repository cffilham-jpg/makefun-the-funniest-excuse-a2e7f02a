import os
from pathlib import Path


ENTRY = "I vibrated myself off the charger."


if __name__ == "__main__":
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(ENTRY.encode("utf-8"))
