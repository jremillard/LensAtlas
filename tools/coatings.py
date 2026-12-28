"""Calculates the coatings in coatings/ from their layers and compares them with what their sources print.

    python tools/coatings.py                 # checks every coating, writes coatings/coatings.csv
    python tools/coatings.py --write         # also writes every response.csv again
    python tools/coatings.py US8817371B1     # only the coatings with this in their path

Needs numpy and jsonschema. The format itself is checked by tools/coating_format.py.
"""

import argparse
import csv
import functools
import sys

import numpy as np
from coating_format import COATINGS, coating_files, coating_path, grid, load, read_table

COLUMNS = ["side", "nm", "degrees", "Rs", "Rp", "Ts", "Tp", "rs", "rp", "ts", "tp"]


@functools.cache
def table(path):
    return np.array([[float(row[key]) for key in ("nm", "n", "k")] for row in read_table(path)]).T


def index(entry, nm):
    """n + ik at the wavelengths, of a layer, incident medium or substrate."""
    if "index" in entry:
        return np.full(len(nm), complex(entry["index"], entry.get("extinction", 0)))
    known, n, k = table(COATINGS / "materials" / f"{entry['material']}.csv")
    if nm.min() < known[0] - 1e-6 or nm.max() > known[-1] + 1e-6:
        raise ValueError(f"{entry['material']} is known from {known[0]} to {known[-1]} nm only")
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
    def __init__(self, file):
        self.file = file
        self.name = coating_path(file)
        self.data = load(file)

    def response(self, nm, degrees, back=False, substrate=None):
        nm = np.atleast_1d(np.asarray(nm, float))
        stack = [(index(layer, nm), layer["thickness_nm"]) for layer in self.data["layers"]]
        front, behind = index(self.data["incident_medium"], nm), index(substrate or self.data["substrate"], nm)
        if back:
            front, behind, stack = behind, front, stack[::-1]
        return response(front, stack, behind, nm, degrees)

    def calculate(self, row):
        """The value of a row of the expected results, in percent or degrees."""
        nm, angles = row["wavelength_nm"], row["angle_deg"]
        nm = np.arange(nm["min"], nm["max"] + 0.5) if isinstance(nm, dict) else [nm]
        angles = np.linspace(angles["min"], angles["max"], 17) if isinstance(angles, dict) else [angles]
        values = []
        for angle in angles:
            r, t = self.response(nm, angle, substrate=row.get("substrate"))
            if row["quantity"] == "phase_difference":
                values.append(np.degrees(np.angle(r[0] / r[1])) % 360)
                continue
            power = [abs(x) ** 2 * 100 for x in (r if row["quantity"] == "reflectance" else t)]
            values.append({"s": power[0], "p": power[1], "mean": (power[0] + power[1]) / 2}[row["polarization"]])
        summary = {"at": np.mean, "average": np.mean, "maximum": np.max, "minimum": np.min}
        return summary[row["statistic"]](values)

    def compare(self):
        for row in self.data["expected_results"]:
            found, value, tolerance = self.calculate(row), row["value"], row["tolerance"]
            good = {
                "equal": abs(found - value) <= tolerance,
                "at_most": found <= value + tolerance,
                "at_least": found >= value - tolerance,
            }[row["comparison"]]
            yield row, found, good

    def response_rows(self):
        nm = grid(self.data["response"]["wavelength_nm"])
        angles = grid(self.data["response"]["angle_deg"])
        for side in ("front", "back"):
            blocks = [self.response(nm, angle, side == "back") for angle in angles]
            for i, wave in enumerate(nm):
                for angle, (r, t) in zip(angles, blocks):
                    amplitudes = [r[0][i], r[1][i], t[0][i], t[1][i]]
                    powers = [f"{abs(x) ** 2:.6f}" for x in amplitudes]
                    phases = [f"{np.degrees(np.angle(x)):.2f}" if abs(x) > 1e-9 else "0" for x in amplitudes]
                    yield [side, f"{wave:g}", f"{angle:g}", *powers, *phases]

    def write_response(self):
        with open(self.file.parent / "response.csv", "w", encoding="utf-8", newline="") as file:
            file.write("# Calculated from coating.json by tools/coatings.py. The columns are described in\n")
            file.write("# coatings/schema/response.table.json\n")
            writer = csv.writer(file, lineterminator="\n")
            writer.writerow(COLUMNS)
            writer.writerows(self.response_rows())

    def response_is_current(self):
        """Compares the powers. A phase that is nearly free, where there is hardly any light, may differ."""
        written = read_table(self.file.parent / "response.csv")
        fresh = [dict(zip(COLUMNS, row)) for row in self.response_rows()]
        return (
            len(written) == len(fresh)
            and all(abs(float(a[key]) - float(b[key])) < 2e-6 for a, b in zip(written, fresh) for key in COLUMNS[1:7])
            and all(
                abs((float(a[low]) - float(b[low]) + 180) % 360 - 180) < 0.05
                for a, b in zip(written, fresh)
                for high, low in zip(COLUMNS[3:7], COLUMNS[7:])
                if float(b[high]) > 1e-5
            )
        )


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawTextHelpFormatter)
    parser.add_argument("only", nargs="?", default="", help="part of a path")
    parser.add_argument("--write", action="store_true", help="write response.csv")
    options = parser.parse_args()
    bad, catalog = False, []
    for file in coating_files():
        coating = Coating(file)
        if options.only not in coating.name:
            continue
        rows = list(coating.compare())
        matches = sum(good for _, _, good in rows)
        print(f"{coating.name}: {matches} of {len(rows)} values match")
        for row, found, good in rows:
            limit = "" if row["comparison"] == "equal" else row["comparison"].replace("_", " ") + " "
            print(f"  {'  ' if good else 'X '}{row['id']}: {limit}{row['value']} {row['unit']}, calculated {found:.3f}")
        if options.write:
            coating.write_response()
        elif not coating.response_is_current():
            bad = True
            print("  PROBLEM: response.csv does not follow from the layers. Run with --write")
        data = coating.data
        catalog.append([
            coating.name, data["title"], data["type"], len(data["layers"]), data["source"]["document"],
            data["confidence"]["level"], len(rows), matches,
        ])  # fmt: skip
    if not options.only and not bad:
        with open(COATINGS / "coatings.csv", "w", encoding="utf-8", newline="") as file:
            writer = csv.writer(file, lineterminator="\n")
            writer.writerow(["path", "title", "type", "layers", "source", "confidence", "printed_values", "matching"])
            writer.writerows(catalog)
    return bad


if __name__ == "__main__":
    sys.exit(main())
