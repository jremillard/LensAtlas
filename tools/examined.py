"""Has a patent or paper been looked at before? Asks catalog/examined.csv.

    python tools/examined.py US9128273 10.3390/mi15010064
    python tools/examined.py --owner Zeiss --verdict unread
"""

import argparse
import csv
import re
import sys

from atlas import ROOT

LIST = ROOT / "catalog" / "examined.csv"
COLUMNS = ["source", "published", "owner", "title", "verdict", "lenses", "reason", "look_again"]
COLUMNS += ["special_features", "read_by", "examined"]
VERDICTS = {
    "used": "at least one lens is in designs/",
    "duplicate": "all its usable lenses are in designs/ from another source",
    "rejected": "has lens tables, but they can't be used as a reference",
    "unread": "may have usable lenses, but nobody has managed to read them",
    "not useful": "has no lens that a simulation could be compared with",
}


def key(source):
    """The same for US9128273, US 9,128,273 B2 and US-9128273-B2; DOIs are kept."""
    text = re.sub(r"^(https?://)?(dx\.)?doi\.org/", "", source.strip())
    if text.startswith("10."):
        return text.lower().replace("/", "_")
    text = re.sub(r"[\s,.:-]", "", text.upper())
    if re.fullmatch(r"\d{9}", text) and "." in source:
        text = "ARXIV" + text
    if text.isdigit():
        text = "US" + text
    if re.fullmatch(r"US0*\d+[A-Z]\d?|USRE\d+[A-Z]\d?", text):
        text = re.sub(r"[A-Z]\d?$", "", text)
    return text


def load():
    with open(LIST, encoding="utf-8", newline="") as file:
        return list(csv.DictReader(file))


def save(rows):
    def order(row):
        country = re.match(r"[A-Z]*", row["source"]).group() or "~"
        number = re.search(r"\d+", row["source"])
        return country, int(number.group()) if number else 0, row["source"]

    with open(LIST, "w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, COLUMNS, lineterminator="\n")
        writer.writeheader()
        writer.writerows(sorted(rows, key=order))


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawTextHelpFormatter)
    parser.add_argument("sources", nargs="*", help="patent numbers or DOIs")
    parser.add_argument("--owner", help="part of the owner's name")
    parser.add_argument("--title", help="part of the title")
    parser.add_argument("--verdict", choices=VERDICTS)
    parser.add_argument("--feature", help="part of the special features, such as zernike")
    args = parser.parse_args()
    rows = load()
    if args.sources:
        known = {key(row["source"]): row for row in rows}
        for source in args.sources:
            row = known.get(key(source))
            print(f"{source}: not examined yet" if row is None else describe(row))
        return
    wanted = {"owner": args.owner, "title": args.title, "special_features": args.feature}
    for row in rows:
        if args.verdict in (None, row["verdict"]) and all(
            text is None or text.lower() in row[column].lower() for column, text in wanted.items()
        ):
            print(describe(row))


def describe(row):
    text = f"{row['source']} ({row['published'][:4]}, {row['title']}): {row['verdict']}, {row['lenses']} lenses"
    return text + "".join(f"; {row[name]}" for name in ("reason", "look_again") if row[name])


if __name__ == "__main__":
    sys.exit(main())
