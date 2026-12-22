"""The mosquito's line at 3:27 a.m., written to /output/entry.txt for make.fun.

The entry is one funny line, at most 100 characters, spoken by the mosquito
that found its target at 3 a.m.: it names the time, the place in the room
and the spot on the body it bit, with no explanation and no second line.
"""

from pathlib import Path

LINE = "3:27 a.m., on your white noise machine: I bit your left eyelid. It said ocean. It's a fan. I'm real."
LIMIT = 100
TARGET = Path("/output") / "entry.txt"


def write_entry(text: str = LINE) -> str:
    body = text.strip()
    if "\n" in body or "\r" in body:
        raise ValueError("entry must be a single line")
    if not 1 <= len(body) <= LIMIT:
        raise ValueError(f"entry must be 1-{LIMIT} characters, got {len(body)}")
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    staged = TARGET.with_name(TARGET.name + ".partial")
    staged.write_text(body, encoding="utf-8")
    staged.replace(TARGET)
    kept = TARGET.read_text(encoding="utf-8")
    if kept != body:
        raise IOError("entry.txt did not keep what was written")
    return kept


if __name__ == "__main__":
    write_entry()
