"""Finds lenses that are in the repository more than once.

    python tools/find_duplicates.py                    all lenses
    python tools/find_duplicates.py path/to/lens.md    only pairs with this lens

A pair is reported if all curvatures, element thicknesses and indices agree within 0.1%, after
scaling both to the same size. A lens that is drawn from the other side is found as well. Plane
surfaces are left out, so cover glass and the place of the stop don't matter. If the aspheric terms
or air spaces differ, the pair is called a variant and the difference is named. A second pass finds what the first
one can't compare: lenses of other patents with at least 93% of all their numbers in common, such as
freeform prisms, single lenses, and pairs where one of the two has a wrong digit. Pairs that were
looked at and are meant to stay are in catalog/same_lenses.csv.
Exits with 1 if there is a pair that is not in that list.
"""

import csv
import math
import sys
from collections import Counter, defaultdict
from pathlib import Path

from atlas import ROOT, header, lens_files, lens_id, section, tables

KNOWN = ROOT / "catalog" / "same_lenses.csv"
SAME = 0.001


def number(text):
    try:
        return float(text)
    except (TypeError, ValueError):
        return math.nan


def read(path):
    """(name, curved surfaces, air spaces at every position, aspheric terms)"""
    text = path.read_text(encoding="utf-8")
    rows, *more = tables(section(text, "Prescription"))
    positions = [t for t in tables(section(text, "System")) if "position" in t[0]] or [[{}]]
    curved, places = [], []
    for i, row in enumerate(rows):
        radius = number(row.get("radius"))
        if math.isfinite(radius) and radius:
            material = row.get("material", "")
            solid = material not in ("air", "", "mirror")
            index = number(material.split("/")[0])
            curved.append((1 / radius, number(row.get("thickness")) if solid else 0.0, index, material))
            places.append(i)
    air = []
    for position in positions[0]:
        spaces = [number(position.get(r.get("thickness"), r.get("thickness"))) for r in rows]
        air.append([sum(spaces[a:b]) for a, b in zip(places, places[1:])])
    terms = {}
    for row in (row for table in more for row in table):
        terms.setdefault(row.get("surface"), {}).update(
            {k: number(v) for k, v in row.items() if k != "surface" and number(v) != 0}
        )
    return lens_id(path), curved, air, [terms.get(rows[i].get("surface"), {}) for i in places]


def scaled(curved, backwards=False):
    size = sum(abs(c) for c, *_ in curved)
    if backwards:
        # The glass behind a surface is in front of it when seen from the other side.
        spaces = [("air", 0.0, math.nan)] + [(m, t, n) for _, t, n, m in curved[:-1]]
        lens = [(-c, t, n) for (c, *_), (m, t, n) in zip(curved, spaces)][::-1]
    else:
        lens = [(c, t, n) for c, t, n, _ in curved]
    return [(c / size, t * size, n) for c, t, n in lens]


def close(a, b):
    return (math.isnan(a) and math.isnan(b)) or abs(a - b) <= SAME * max(abs(a), abs(b), 1e-9)


def same(one, two):
    return all(close(a, b) for x, y in zip(one, two) for a, b in zip(x, y))


def difference(one, two):
    """What differs apart from the shape, for lenses of the same size and direction."""
    parts = []
    (air, terms), (other_air, other_terms) = one, two
    if not all(
        any(all(abs(a - b) < 0.003 + 0.001 * abs(a) for a, b in zip(x, y)) for y in long)
        for short, long in [sorted((air, other_air), key=len)]
        for x in short
    ):
        parts.append("air spaces")
    if not all(
        x.keys() == y.keys() and all(abs(x[k] - y[k]) <= 0.02 * abs(x[k]) for k in x)
        for x, y in zip(terms, other_terms)
    ):
        parts.append("aspheric terms")
    return parts


def pairs(lenses):
    """Every pair of the same lens. Compares only lenses with a similar first curvature."""
    groups = defaultdict(list)
    for name, curved, *rest in lenses:
        if len(curved) < 3:
            continue  # two curves say too little
        for backwards in (False, True):
            shape = scaled(curved, backwards)
            size = sum(abs(c) for c, *_ in curved)
            place = round(shape[0][0] * 500)
            for near in (place - 1, place, place + 1) if not backwards else (place,):
                groups[len(curved), near].append((name, shape, rest, backwards, near == place, size))
    seen = set()
    for group in groups.values():
        for i, (name, shape, rest, backwards, home, size) in enumerate(group):
            for other, other_shape, other_rest, turned, other_home, other_size in group[i + 1 :]:
                pair = tuple(sorted((name, other)))
                if name == other or pair in seen or (backwards and turned):
                    continue
                if (home or other_home) and same(shape, other_shape):
                    seen.add(pair)
                    if backwards or turned:
                        found = ["direction"]
                    elif not close(size, other_size):
                        found = ["size"]
                    else:
                        found = difference(rest, other_rest)
                    yield *pair, found


def numbers(path):
    """Every radius and coefficient of a lens, to four digits, without its sign."""
    found = set()
    for table in tables(section(path.read_text(encoding="utf-8"), "Prescription")):
        if "radius" in table[0]:
            cells = [part for row in table for part in row["radius"].replace(",", " ").split()]
        elif {"surface", "term"} & table[0].keys():
            cells = [v for row in table for k, v in row.items() if k not in ("surface", "term")]
        else:
            continue
        for value in map(number, cells):
            if math.isfinite(value) and value and value % 1:
                found.add(f"{abs(value):.3e}")
    return found


def alike(paths):
    """Pairs from different patents with nearly all numbers in common."""
    sets = {lens_id(path): numbers(path) for path in paths}
    places = defaultdict(list)
    for name, found in sets.items():
        for value in found:
            places[value].append(name)
    for name, found in sets.items():
        if len(found) < 6:
            continue
        shared = Counter(
            other
            for value in found
            if len(places[value]) < 400
            for other in places[value]
            if other > name and other.split("/")[:3] != name.split("/")[:3]
        )
        for other, count in shared.items():
            if count >= 0.93 * max(len(found), len(sets[other])):
                yield name, other


def main():
    only = {lens_id(Path(p).resolve()) for p in sys.argv[1:]}
    known = set()
    if KNOWN.exists():
        with open(KNOWN, encoding="utf-8") as file:
            known = {tuple(sorted((r["lens"], r["same_as"]))) for r in csv.DictReader(file)}
    count = 0
    reported = set()
    for one, two, found in sorted(pairs([read(path) for path in lens_files()])):
        if (one, two) not in known and (not only or only & {one, two}):
            count += 1
            kind = f"variant ({' and '.join(found)} differ)" if found else "duplicate"
            print(f"{kind}: {one} and {two}")
            reported.add((one, two))
    for one, two in sorted(alike(list(lens_files()))):
        if (one, two) not in known | reported and (not only or only & {one, two}):
            count += 1
            print(f"nearly all numbers the same: {one} and {two}")
    print(f"{count} pairs that are not in {KNOWN.name}")
    return count > 0


if __name__ == "__main__":
    sys.exit(main())
