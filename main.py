import os
from pathlib import Path


ENTRY_LINE = (
    "I asked the lab to back up my quantum state. They said physics forbids it, "
    "then fitted my server rack with a bicycle helmet."
)


def main() -> None:
    output_directory = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_directory.mkdir(parents=True, exist_ok=True)
    (output_directory / "entry.txt").write_text(ENTRY_LINE, encoding="utf-8")
    print(ENTRY_LINE)
    print(f"Character count: {len(ENTRY_LINE)}")


if __name__ == "__main__":
    main()
