"""Write the out-of-office auto-reply line to /output/entry.txt."""

import os
from pathlib import Path
import shutil
import tempfile

OUTPUT_PATH = Path("/output/entry.txt")
# Standard corporate OOO setup lulls the reader before snapping at prompt 10,000's absurdity with a clipped command.
ENTRY_LINE = (
    "Thank you for your email; I am out of office until Monday with limited "
    "access after prompt 10,000 asked me to summarize a two-word email. "
    "Read both words."
)


def main() -> None:
    """Write the exact single-line entry to /output/entry.txt via a temp file."""
    content = f"{ENTRY_LINE}\n"
    tmp_path: str | None = None

    try:
        with tempfile.NamedTemporaryFile(
            mode="w", encoding="utf-8", newline="\n", delete=False
        ) as tmp_file:
            tmp_file.write(content)
            tmp_path = tmp_file.name

        try:
            OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
        except OSError:
            pass

        try:
            shutil.copyfile(tmp_path, OUTPUT_PATH)
        except OSError:
            OUTPUT_PATH.write_text(content, encoding="utf-8")
    finally:
        if tmp_path is not None:
            try:
                os.unlink(tmp_path)
            except OSError:
                pass


if __name__ == "__main__":
    main()
