"""Just one more dependency: one line, 200 characters or fewer."""
import os

ENTRY = (
    "I need one more dependency: a 12-line package that imports 400 of "
    "its closest friends to tell me if a number is even, because writing "
    "% 2 myself felt dangerously independent."
)


def main() -> None:
    assert len(ENTRY) <= 200, len(ENTRY)
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    os.chmod(path, 0o644)
    print(f"wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()
