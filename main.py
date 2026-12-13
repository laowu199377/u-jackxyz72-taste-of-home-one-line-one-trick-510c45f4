"""One home recipe line: a dish plus the trick that makes it taste like home.

Tomato-egg is the dish I grew up on, always spooned over rice. The trick is
order: tomatoes first until they slump into sauce, eggs folded in last so
they stay silky instead of turning rubbery. Dad's three "salt checks" are
the part everyone at our table recognises.
"""

from pathlib import Path

# The whole entry: dish, sensory detail, one doable move, family aside.
LINE = (
    "Grandma's tomato-egg tastes like home spooned over steaming rice, "
    "tomatoes collapsed into jammy sauce, eggs folded in last so they stay "
    "silky — Dad still 'checks the salt' three times."
)

OUTPUT_FILE = Path("/output/entry.txt")


def check_entry(text: str) -> str:
    """Mirror the gate: UTF-8, 1-200 characters, not only whitespace."""
    if not text.strip():
        raise ValueError("entry must not be blank")
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(text)}")
    text.encode("utf-8")
    return text


def main():
    line = check_entry(LINE)
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
