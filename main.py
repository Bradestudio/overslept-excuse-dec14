"""Write the one-line oversleeping excuse for the make.fun bounty."""

from pathlib import Path

LINE = (
    "Sorry, my 7 a.m. alarm rang inside my dream, "
    "so I snoozed it there and assumed that counted."
)


def main() -> None:
    try:
        output_dir = Path("/output")
        output_dir.mkdir(parents=True, exist_ok=True)
        (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    except OSError:
        # Local fallback when /output is not writable outside the grader.
        output_dir = Path("output")
        output_dir.mkdir(parents=True, exist_ok=True)
        (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
