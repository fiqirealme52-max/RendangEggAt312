"""Fridge-light witness statement: one line, no alibi survives it."""

from pathlib import Path

WITNESS_STATEMENT = (
    "At 3:12, I lit Dad's last rendang egg you ate, calling waste a sin; "
    "at breakfast you blamed your brother, costing his allowance, "
    "missing Dad's note: 'For you.'"
)


def deliver(statement: str) -> None:
    primary = Path("/output/entry.txt")
    try:
        primary.parent.mkdir(parents=True, exist_ok=True)
        primary.write_text(statement + "\n", encoding="utf-8")
    except OSError:
        fallback = Path("./output/entry.txt")
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(statement + "\n", encoding="utf-8")


if __name__ == "__main__":
    deliver(WITNESS_STATEMENT)
