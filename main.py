"""Write the keys' one-sentence excuse to /output/entry.txt.

The keys plead their case like tenants caught enjoying the place:
grocery bags for company, a spare under the mat promoted over them,
and a rent-free life they were in no hurry to give up.
"""

from pathlib import Path

EXCUSE = (
    "In our defense, you left us beside the grocery bags, called the "
    "spare under the mat 'the responsible one,' and expected us to "
    "guard a house we technically live in rent-free."
)


def check_excuse(text: str) -> None:
    """Hold the line to the brief: one sentence, inside the size cap."""
    if not 1 <= len(text) <= 200:
        raise ValueError("excuse must fit the 1-200 character gate")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("excuse must be exactly one sentence")
    if "rent-free" not in text:
        raise ValueError("the punchline went missing")


def main() -> None:
    check_excuse(EXCUSE)
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
