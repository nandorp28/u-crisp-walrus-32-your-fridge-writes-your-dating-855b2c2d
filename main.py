"""Write the fridge's dating-profile line to the output directory."""

import os
from pathlib import Path


PROFILE_TRAITS = "Loyal, low-maintenance, and fluent in disappointment"
SHAKES_CHILLED = 31
VISIT_TIME = "2:47 a.m."


def build_line() -> str:
    """Assemble one sentence in the fridge's earnest profile voice."""
    betrayal = (
        f"I chilled {SHAKES_CHILLED} protein shakes for a man who drank one, "
        "bought a blender"
    )
    sting = f"now visits at {VISIT_TIME} to ask if we're still good"
    return f"{PROFILE_TRAITS}: {betrayal}, and {sting}."


def check_line(line: str) -> None:
    """Assert the gate and the brief's load-bearing elements."""
    assert 1 <= len(line) <= 200, len(line)
    # One sentence: the only ". " is inside the "a.m." timestamp.
    assert line.endswith(".") and line.count(". ") == 1 and "a.m. to" in line
    assert "31 protein shakes" in line
    assert "2:47 a.m." in line
    assert "bought a blender" in line
    assert line.endswith("ask if we're still good.")


def main() -> None:
    line = build_line()
    check_line(line)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
    except OSError:
        output_dir = Path(__file__).resolve().parent / "output"
        output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
