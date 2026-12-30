"""Read the lens tables of the patents in ``downloads/patent_text``.

    python tools/patent_reader/read.py                 # texts of patents not examined before
    python tools/patent_reader/read.py US-10007087-B2  # only these, examined or not
    python tools/patent_reader/read.py --dry-run ...   # print the verdicts, write nothing

Writes ``downloads/reading/US<number>.json`` for patents with a lens that passes the checks, and
``downloads/reading/patents_searched.csv`` with one line for every patent. Nothing in the repository
changes until ``python tools/import_patents.py`` is run on that folder.

Needs numpy only. A thousand patents take about seven minutes on four cores. Results are cached in
``downloads/work`` until one of the reading programs changes.
"""

# ruff: noqa: E501

import argparse
import collections
import csv
import hashlib
import json
import multiprocessing
import pickle
import re
import signal
from pathlib import Path

import check
from export import clean, dump, export, same_lens
from patent_text import READING, TEXTS, WORK, load

import atlas  # noqa: I001, patent_text sets the path
import examined

SEARCHED = READING / "patents_searched.csv"
EXCLUDED = Path(__file__).with_name("excluded.csv")
HEADER = (
    "patent,guid,date,assignee,title,result,lens_tables,kept,duplicates,rejected,unread,"
    "reasons,special_features"
).split(",")

# Words that mark surfaces, materials and layouts which the reader or Optiland may not
# handle yet. A patent gets the tag if its text has the word five times or more.
FEATURES = {
    "zernike": r"zernike",
    "forbes_q": r"\bforbes\b|\bq-?con\b|\bqbfs\b|\bq-?type asph",
    "chebyshev": r"chebyshev",
    "nurbs": r"nurbs|b-spline",
    "biconic": r"\bbi-?conic(?! ?(?:lens|glass))",
    "toric": r"\btoric|toroid",
    "cylinder": r"cylindrical (?:lens|surface)|anamorphic",
    "xy_polynomial": r"\bxy[- ]polynomial|x-?y polynomial|polynomial (?:free|surface)",
    "freeform": r"free-?form|free-?curved",
    "diffractive": r"diffracti(?:ve|on) (?:optical )?(?:surface|element|grating|structure)"
    r"|phase difference function|optical path difference function",
    "gradient_index": r"gradient[- ](?:refractive )?index|refractive index distribution"
    r"|\bgrin\b",
    "reflecting": r"\bmirrors?\b|reflecting surface|prism",
    "tilted": r"decent(?:er|re)|tilt(?:ed)? (?:angle|surface)",
    "fresnel": r"fresnel",
    "metasurface": r"meta-?(?:surface|lens)|metalens",
    "liquid_lens": r"liquid lens|deformable",
}
FEATURES = {name: re.compile(words, re.I) for name, words in FEATURES.items()}


def number(guid: str) -> str:
    """US-10007087-B2 is patent 10007087."""
    return re.search(r"US-(\w+?)-", guid)[1]


def features(record: dict) -> str:
    parts = (record.get(k) or "" for k in ("briefHtml", "descriptionHtml", "claimsHtml"))
    plain = re.sub(r"<[^>]+>", " ", " ".join(parts))
    return " ".join(k for k, words in FEATURES.items() if len(words.findall(plain)) >= 5)


def timeout(*_):
    raise TimeoutError


def read(guid: str) -> list[tuple]:
    """All lens tables of one patent, each with the result of the checks. At most five
    minutes for a patent."""
    signal.signal(signal.SIGALRM, timeout)
    signal.alarm(300)
    check.BUD[0] = 120.0
    found = []
    try:
        record, designs = check.designs(guid)
        assignee = (record["assigneeName"] or [""])[0]
        for i, design in enumerate(designs):
            try:
                result = check.check(design)
            except TimeoutError:
                raise
            except Exception as error:  # a table that is not what it seems
                result = {"ok": False, "why": f"EXC {error!r}"[:64]}
            result.pop("els", None)
            found.append((guid, i, assignee, design, result))
    except Exception as error:
        failed = {"ok": False, "why": f"ERR {error!r}"[:64]}
        found.append((guid, -1, "", None, failed))
    signal.alarm(0)
    return found


def read_all(guids: list[str]) -> list[tuple]:
    names = "tables aspheres printed raytrace check patent_text".split()
    code = b"".join(Path(__file__).with_name(f"{n}.py").read_bytes() for n in names)
    cache = WORK / hashlib.md5(code).hexdigest()
    cache.mkdir(parents=True, exist_ok=True)
    results = {}
    for path in cache.glob("*.pkl"):
        results.update(pickle.loads(path.read_bytes()))
    todo = [g for g in guids if g not in results]
    print(f"{len(guids)} patents, {len(todo)} not read before", flush=True)
    with multiprocessing.Pool() as pool:
        for i in range(0, len(todo), 400):
            part = todo[i : i + 400]
            new = dict(zip(part, pool.imap(read, part)))
            (cache / f"{part[0]}.pkl").write_bytes(pickle.dumps(new))
            results.update(new)
            print(i + len(part), "read", flush=True)
    return [row for g in guids for row in results[g]]


def summary(guid: str, verdicts: list[list]) -> dict:
    """One line of patents_searched.csv."""
    record = load(guid)
    count = collections.Counter(v[2] for v in verdicts)
    reasons = collections.Counter(v[3] for v in verdicts if v[2] != "accepted")
    if count["accepted"]:
        result = "kept"
    elif count["duplicate"]:
        result = "duplicate"
    else:
        result = "rejected" if count["rejected"] else "unread"
    return {
        "patent": number(guid),
        "guid": guid,
        "date": (record["datePublished"] or "")[:10],
        "assignee": clean((record["assigneeName"] or [""])[0]),
        "title": clean(record["inventionTitle"]),
        "result": result if verdicts else "no lens table",
        "lens_tables": len(verdicts),
        "kept": count["accepted"],
        "duplicates": count["duplicate"],
        "rejected": count["rejected"],
        "unread": count["unread"],
        "reasons": " | ".join(f"{n}x {reason}" for reason, n in reasons.most_common()),
        "special_features": features(record),
    }


def known_lenses(again: set[str]) -> dict:
    """The lenses in designs/US, so that a lens in a second patent is recognized."""
    seen = {}
    for path in (atlas.DESIGNS / "US").rglob("lens.md"):
        name = atlas.lens_id(path)
        patent = re.match(r"US((?:RE)?\d+)", name.split("/")[2])[1]
        body = path.read_text(encoding="utf-8")
        if patent in again or "- reading: program" not in body:
            continue
        rows = atlas.tables(atlas.section(body, "Prescription"))[0]
        moving = atlas.tables(atlas.section(body, "System"))
        first = moving[0][0] if moving else {}
        radii = [row["radius"] for row in rows]
        try:
            key = same_lens(
                [0.0 if r == "infinity" else 1 / float(r) for r in radii],
                [1.0 if r["material"] == "air" else float(r["material"].split(" / ")[0]) for r in rows],
                [float(first.get(r["thickness"], r["thickness"])) for r in rows[:-1]],
            )
        except ValueError:  # a toroid, a mirror or a glass name: not one of the program's own lenses
            continue
        seen[key] = f"{patent} {name.split('/')[-1]}"
    return seen


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("guids", nargs="*")
    parser.add_argument("--dry-run", action="store_true")
    options = parser.parse_args()
    done = {examined.key(row["source"]) for row in examined.load()}
    guids = options.guids or sorted(
        p.stem for p in TEXTS.glob("*.gz") if examined.key(p.stem) not in done
    )
    with open(EXCLUDED, encoding="utf-8") as file:
        excluded = {(r["patent"], int(r["design"])) for r in csv.DictReader(file)}
    seen = known_lenses({number(g) for g in guids})
    rows, patents = export(read_all(guids), seen, excluded)
    verdicts = collections.defaultdict(list)
    for row in rows:
        verdicts[row[0]].append(row)
    print(collections.Counter(row[2] for row in rows))
    if options.dry_run:
        for row in rows:
            print(*row, sep="  ")
        return

    READING.mkdir(parents=True, exist_ok=True)
    for path in READING.glob("US*.json"):
        path.unlink()
    for name, patent in patents.items():
        (READING / f"US{name}.json").write_text(dump(patent), encoding="utf-8")
    with open(SEARCHED, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, HEADER, lineterminator="\n")
        writer.writeheader()
        writer.writerows(summary(guid, verdicts[number(guid)]) for guid in guids)


if __name__ == "__main__":
    main()
