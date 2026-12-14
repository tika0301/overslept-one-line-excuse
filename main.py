#!/usr/bin/env python3
"""One-liner entry: the funniest excuse you overslept with.

The joke: the alarm worked perfectly — the dream self was the problem,
hitting snooze, negotiating, and somehow getting promoted for it.
Gate is 120 characters; the line below is 98.
"""

from pathlib import Path

LINE = (
    "My alarm did go off—my dream self hit snooze, negotiated, "
    "and got promoted to manager of mornings."
)
OUTPUT_PATH = Path("/output/entry.txt")


def emit() -> None:
    """Print the line and best-effort write it where the harness reads."""
    print(LINE)
    try:
        OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
        OUTPUT_PATH.write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        pass


if __name__ == "__main__":
    emit()
