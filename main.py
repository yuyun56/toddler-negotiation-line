import os
from pathlib import Path

ENTRY = "One more story, no peas, and I sleep after — deal? Pinky promise, no take-backs!"


def main() -> None:
    assert ENTRY and "\n" not in ENTRY and len(ENTRY) <= 120, "entry must be one line within 120 characters"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
