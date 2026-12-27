"""Reads lens.md files. Only needs the Python standard library."""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DESIGNS = ROOT / "designs"


def lens_files():
    return sorted(DESIGNS.rglob("lens.md"))


def lens_id(path):
    """The path below designs/, such as US/9128/US9128273B2/example-1."""
    return path.parent.relative_to(DESIGNS).as_posix()


def header(text):
    """The ``- key: value`` lines between the title and the first section."""
    lines = text.split("\n## ", 1)[0].splitlines()
    pairs = (line.split(":", 1) for line in lines[1:] if ":" in line)
    return {key.strip("- "): value.strip() for key, value in pairs}


def section(text, name):
    for part in text.split("\n## ")[1:]:
        title, _, body = part.partition("\n")
        if title.strip() == name:
            return body
    return None


def tables(body):
    """Every table as a list of dicts."""
    result, rows = [], []
    for line in [*body.splitlines(), ""]:
        if line.startswith("|"):
            rows.append([cell.strip() for cell in line.strip().strip("|").split("|")])
        elif rows:
            result.append([dict(zip(rows[0], row)) for row in rows[2:]])
            rows = []
    return result


def expected(text):
    """The table of expected results."""
    return tables(section(text, "Expected results"))[0]
