"""Calculates the coatings in coatings/ from their layers and compares them with what their sources print.

    python tools/coatings.py                 # checks every coating, writes coatings/coatings.csv
    python tools/coatings.py --write         # also writes every response.csv again
    python tools/coatings.py US8817371B1     # only the coatings with this in their path

Needs numpy. coatings/FORMAT.md describes the files.
"""

import argparse
import csv
import functools
import sys

import numpy as np
from atlas import ROOT, expected, header, section, tables

COATINGS = ROOT / "coatings"
HEADER = ["coating", "source", "example", "type", "layers", "in_front", "behind", "range_nm", "angles_deg"]
HEADER += ["step_nm", "confidence", "reading"]
SECTIONS = ["Description", "Layers", "Materials", "Expected results", "Confidence", "Notes"]
LAYER_COLUMNS = ["layer", "material", "index", "thickness_nm", "printed"]
RESULT_COLUMNS = ["id", "quantity", "over", "nm", "degrees", "light", "behind", "match", "value", "unit", "tolerance"]
RESULT_COLUMNS += ["evidence", "where"]


@functools.cache
def table(name):
    with open(COATINGS / "materials" / f"{name}.csv", encoding="utf-8") as file:
        rows = csv.DictReader(line for line in file if not line.startswith("#"))
        return np.array([[float(row[key]) for key in ("nm", "n", "k")] for row in rows]).T


def index(material, nm):
    """n + ik at the wavelengths. A material is a file in coatings/materials, or a plain number."""
    try:
        return np.full(len(nm), complex(float(material)))
    except ValueError:
        known, n, k = table(material)
    if nm.min() < known[0] - 1e-6 or nm.max() > known[-1] + 1e-6:
        raise ValueError(f"{material} is known from {known[0]} to {known[-1]} nm only")
    return np.interp(nm, known, n) + 1j * np.interp(nm, known, k)


def response(front, layers, behind, nm, degrees):
    """Amplitudes r and t, each for s and p. ``layers`` are (index, thickness in nm) in the order the light
    meets them. Fields go as exp(-iwt), so absorption is a positive k. |r|^2 and |t|^2 are the reflected and
    transmitted part of the power. Straight on, r of p is minus r of s: each ray has its own p direction."""
    sine = front * np.sin(np.radians(degrees))

    def climb(n):
        root = np.sqrt(n**2 - sine**2 + 0j)
        return np.where((root.imag < 0) | ((root.imag == 0) & (root.real < 0)), -root, root)

    r, t = [], []
    for p in (False, True):
        tilt = (lambda n: n**2 / climb(n)) if p else climb
        first, last = tilt(front), tilt(behind)
        electric, magnetic = np.ones(len(nm), complex), last
        for n, thickness in reversed(layers):
            phase = 2 * np.pi * climb(n) * thickness / nm
            electric, magnetic = (
                np.cos(phase) * electric - 1j * np.sin(phase) / tilt(n) * magnetic,
                -1j * np.sin(phase) * tilt(n) * electric + np.cos(phase) * magnetic,
            )
        total = first * electric + magnetic
        r.append((first * electric - magnetic) / total * (-1 if p else 1))
        t.append(2 * first / total * np.sqrt(np.maximum(last.real, 0) / first.real))
    return r, t


class Coating:
    def __init__(self, path):
        self.path = path
        self.name = path.parent.relative_to(COATINGS).as_posix()
        self.text = path.read_text(encoding="utf-8")
        self.head = header(self.text)
        self.layers = [(row["material"], float(row["thickness_nm"])) for row in self.layer_rows()]

    def layer_rows(self):
        return tables(section(self.text, "Layers"))[0]

    def response(self, nm, degrees, back=False, behind=""):
        nm = np.atleast_1d(np.asarray(nm, float))
        stack = [(index(material, nm), thickness) for material, thickness in self.layers]
        front, behind = index(self.head["in_front"], nm), index(behind or self.head["behind"], nm)
        if back:
            front, behind, stack = behind, front, stack[::-1]
        return response(front, stack, behind, nm, degrees)

    def calculate(self, row):
        """The value of a row of the expected results."""
        low, _, high = row["nm"].partition("-")
        nm = np.arange(float(low), float(high or low) + 0.5, 1.0)
        low, _, high = row["degrees"].partition("-")
        angles = np.linspace(float(low), float(high), 17) if high else [float(low)]
        values = []
        for angle in angles:
            r, t = self.response(nm, angle, behind=row["behind"])
            if row["quantity"] == "phase":  # of s minus that of p
                values.append(np.degrees(np.angle(r[0] / r[1])) % 360)
                continue
            power = [abs(x) ** 2 * 100 for x in (r if row["quantity"] == "R" else t)]
            values.append({"s": power[0], "p": power[1], "mean": (power[0] + power[1]) / 2}[row["light"]])
        return {"at": np.mean, "average": np.mean, "maximum": np.max, "minimum": np.min}[row["over"]](values)

    def compare(self):
        for row in expected(self.text):
            found, value, tolerance = self.calculate(row), float(row["value"]), float(row["tolerance"])
            good = {
                "equal": abs(found - value) <= tolerance,
                "at most": found <= value + tolerance,
                "at least": found >= value - tolerance,
            }[row["match"]]
            yield row, found, good

    def problems(self):
        if list(self.head) != HEADER:
            yield f"header keys are {list(self.head)}"
        if self.head["coating"] != "/".join(self.name.split("/")[-2:]):
            yield "the coating name is not the folder"
        titles = [part.partition("\n")[0].strip() for part in self.text.split("\n## ")[1:]]
        if [s for s in SECTIONS if s in titles or s != "Notes"] != titles:
            yield f"sections are {titles}"
        rows = self.layer_rows()
        if list(rows[0]) != LAYER_COLUMNS:
            yield f"layer columns are {list(rows[0])}"
        if len(rows) != int(self.head["layers"]) or [int(r["layer"]) for r in rows] != list(range(1, len(rows) + 1)):
            yield "the layers are not counted right"
        for row in expected(self.text):
            if list(row) != RESULT_COLUMNS:
                yield f"result columns are {list(row)}"
        if not (self.path.parents[1] / "source.md").exists():
            yield "no source.md"

    def write_response(self):
        low, high = map(float, self.head["range_nm"].split(" to "))
        nm = np.arange(low, high + 1e-6, float(self.head["step_nm"]))
        first, last = map(float, self.head["angles_deg"].split(" to "))
        with open(self.path.parent / "response.csv", "w", encoding="utf-8", newline="") as file:
            file.write(
                "# Calculated from the layers in coating.md by tools/coatings.py. R and T are parts of the power,\n"
            )
            file.write(
                "# rs, rp, ts, tp phases in degrees. front is the side of layer 1. Angles count in the material\n"
            )
            file.write("# on the side the light comes from.\n")
            writer = csv.writer(file, lineterminator="\n")
            writer.writerow(["side", "nm", "degrees", "Rs", "Rp", "Ts", "Tp", "rs", "rp", "ts", "tp"])
            for side in ("front", "back"):
                blocks = {}
                for angle in np.arange(first, last + 1e-6, 5 if last - first < 30 else 10):
                    blocks[angle] = self.response(nm, angle, side == "back")
                for i, wave in enumerate(nm):
                    for angle, (r, t) in blocks.items():
                        amplitudes = [r[0][i], r[1][i], t[0][i], t[1][i]]
                        powers = [f"{abs(x) ** 2:.6f}" for x in amplitudes]
                        phases = [f"{np.degrees(np.angle(x)):.2f}" if abs(x) > 1e-9 else "0" for x in amplitudes]
                        writer.writerow([side, f"{wave:g}", f"{angle:g}", *powers, *phases])


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawTextHelpFormatter)
    parser.add_argument("only", nargs="?", default="", help="part of a path")
    parser.add_argument("--write", action="store_true", help="write response.csv")
    options = parser.parse_args()
    bad, catalog = False, []
    for path in sorted(COATINGS.rglob("coating.md")):
        coating = Coating(path)
        if options.only not in coating.name:
            continue
        problems = list(coating.problems())
        rows = list(coating.compare())
        matches = sum(good for _, _, good in rows)
        print(f"{coating.name}: {matches} of {len(rows)} values match")
        for row, found, good in rows:
            mark = "  " if good else "X "
            limit = "" if row["match"] == "equal" else row["match"] + " "
            print(f"  {mark}{row['id']}: {limit}{row['value']} {row['unit']}, calculated {found:.3f}")
        for problem in problems:
            bad = True
            print("  PROBLEM:", problem)
        if options.write:
            coating.write_response()
        catalog.append([coating.name, *(coating.head[key] for key in HEADER[1:]), len(rows), matches])
    if not options.only and not bad:
        with open(COATINGS / "coatings.csv", "w", encoding="utf-8", newline="") as file:
            writer = csv.writer(file, lineterminator="\n")
            writer.writerow(["path", *HEADER[1:], "printed_values", "matching"])
            writer.writerows(catalog)
    return bad


if __name__ == "__main__":
    sys.exit(main())
