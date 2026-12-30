"""Writes the counts of lenses and the results of the packages into README.md.

    python tools/update_readme.py

Uses catalog/designs.csv, which check_format.py writes, and the CSV files next to the models, which
benchmarks/run.py writes. Only the text between the ``<!-- lenses -->`` and ``<!-- results -->``
marks is replaced.
"""

import csv
import re
from collections import Counter

from atlas import ROOT

BENCHMARKS = ROOT / "benchmarks"
NAMES = {"optiland": "Optiland", "rayoptics": "RayOptics"}


def load(path):
    if not path.exists():
        return []
    with open(path, encoding="utf-8", newline="") as file:
        return list(csv.DictReader(file))


def numbers(text):
    return [abs(float(v)) for v in re.findall(r"-?\d+(?:\.\d+)?", text or "")]


# --- Lenses ----------------------------------------------------------------------------------


def zoom_group(lens):
    focal = numbers(lens["focal_length_mm"])
    ratio = max(focal) / min(focal) if focal else 1
    limits = ((3, "up to 3x"), (6, "3x to 6x"), (12, "6x to 12x"))
    return next((name for limit, name in limits if ratio <= limit), "over 12x")


def element_group(lens):
    count = int(lens["elements"])
    if count <= 3:
        return "1 to 3 elements"
    return f"{count} elements" if count < 8 else "8 elements or more"


def speed_group(lens):
    speed = numbers(lens["f_number"])
    if not speed:
        return "F-number not given"
    return "f/2 or faster" if min(speed) <= 2 else "f/2 to f/4" if min(speed) <= 4 else "slower than f/4"


def field_group(lens):
    field = max(numbers(lens["half_field_deg"]), default=0)
    return "full field 90 to 120 degrees" if field <= 60 else "full field over 120 degrees"


MICROSCOPE = {
    "stereo microscope objective": "stereo microscope objectives",
    "microscope tube lens": "tube lenses",
    "microscope zoom lens": "zoom lenses and zoom objectives",
    "microscope zoom objective": "zoom lenses and zoom objectives",
    "microscope system": "whole microscopes, objective with tube lens",
}


def microscope_group(lens):
    """Objectives by numerical aperture, everything else by what it is."""
    if "microscope objective" not in lens["type"] or lens["type"] in MICROSCOPE:
        return MICROSCOPE.get(lens["type"], "relay, scan and condenser lenses")
    aperture = max(numbers(lens["numerical_aperture"]), default=0)
    if not aperture:
        return "objectives, NA not given"
    if aperture >= 1:
        return "objectives, NA 1 or more (immersion)"
    limits = ((0.2, "below 0.2"), (0.5, "0.2 to 0.5"), (0.8, "0.5 to 0.8"), (1, "0.8 to 1"))
    return "objectives, NA " + next(name for limit, name in limits if aperture < limit)


# Types in the header of lens.md, how the README calls them, and how large groups are divided.
USES = [
    ("Phone and other miniature cameras", ["miniature camera lens"], element_group),
    ("Zoom lenses for cameras", ["zoom lens"], zoom_group),
    ("Camera lenses, normal field", ["camera lens", "lens with several focus positions"], speed_group),
    ("Wide-angle and fisheye", ["wide-angle lens", "fisheye lens", "fisheye zoom lens"], field_group),
    ("Telephoto and other narrow fields", ["telephoto lens"], speed_group),
    ("Infrared", ["infrared lens"], None),
    ("Microscopes and stereo microscopes",
     ["microscope objective", "miniature microscope objective", "microscope relay lens",
      "microscope scan lens", "microscope condenser", *MICROSCOPE], microscope_group),
    ("Endoscopes", ["endoscope objective"], None),
    ("Telescopes", ["telescope, mirrors", "telescope, mirrors and lenses"], None),
    ("Freeform off-axis cameras", ["off-axis camera, mirrors"], None),
    ("Projection, with anamorphic",
     ["projection lens", "zoom projection lens", "anamorphic projection lens", "anamorphic converter"], None),
    ("Lithography", ["lithography, mirrors", "lithography, lenses", "lithography, mirrors and lenses", "lithography lens"], None),
    ("Inspection and measuring", ["inspection lens", "inspection lens, mirrors and lenses"], None),
    ("Spectrometers", ["spectrometer"], None),
    ("Eyepieces and headset displays", ["eyepiece", "headset eyepiece"], None),
    ("Laser scanning, collimators and beam shaping", ["laser scanning lens"], None),
    ("Optical disc lenses", ["optical disc lens"], None),
    ("Viewfinders", ["viewfinder"], None),
    ("Copying and document scanning", ["copying lens"], None),
]  # fmt: skip

# Types that are not in the lists above, by the first of these words that they have.
WORDS = [
    ("microscope", "Microscopes and stereo microscopes"),
    ("endoscop", "Endoscopes"),
    ("lithograph", "Lithography"),
    ("interferomet|inspection|measur|gauge|profil", "Inspection and measuring"),
    ("spectro|monochromator", "Spectrometers"),
    ("telescop", "Telescopes"),
    ("viewfinder|finder", "Viewfinders"),
    ("disc|pickup", "Optical disc lenses"),
    ("copy|copier|reproduction|document|scanner|enlarger", "Copying and document scanning"),
    ("project", "Projection, with anamorphic"),
    ("eyepiece|head-mounted|head-up|loupe|magnifier|reading lens", "Eyepieces and headset displays"),
    ("laser|collimator|scanning|beam", "Laser scanning, collimators and beam shaping"),
    ("infrared|night vision", "Infrared"),
    ("zoom", "Zoom lenses for cameras"),
    ("wide.angle|fisheye", "Wide-angle and fisheye"),
    ("telephoto", "Telephoto and other narrow fields"),
    ("phone|camera module", "Phone and other miniature cameras"),
    ("camera|photographic|macro|video|cinema", "Camera lenses, normal field"),
]


def use(lens):
    for name, types, _ in USES:
        if lens["type"] in types:
            return name
    return next((name for word, name in WORDS if re.search(word, lens["type"])), "Other")


def span(values):
    values = [v for v in values if v]
    if not values:
        return ""
    low, high = (f"{v:,.0f}" if v >= 10 else f"{v:.2g}" for v in (min(values), max(values)))
    return low if low == high else f"{low} to {high}"


def lens_row(name, lenses):
    aspheric = sum(any(w in x["surfaces"] for w in ("asphere", "conic", "freeform", "Forbes", "spline")) for x in lenses)
    elements = [int(x["elements"]) for x in lenses]
    focal = [v for x in lenses for v in numbers(x["focal_length_mm"])]
    cells = [
        name,
        f"{len(lenses):,}",
        f"{len(lenses) - aspheric:,}",
        f"{aspheric:,}",
        span(elements),
        span(focal),
    ]
    return "| " + " | ".join(cells) + " |"


def lens_tables(lenses):
    lines = [
        f"There are **{len(lenses):,} lenses** from {len({x['source'] for x in lenses}):,} sources.",
        "",
        "| use | lenses | no aspheres | aspheric | elements | focal length (mm) |",
        "|---|---:|---:|---:|---|---|",
    ]
    uses = {}
    for x in lenses:
        uses.setdefault(use(x), []).append(x)
    left = uses.get("Other", [])
    for name, _, divide in USES:
        group = uses.get(name, [])
        lines.append(lens_row(f"**{name}**", group))
        if divide:
            parts = {}
            for x in group:
                parts.setdefault(divide(x), []).append(x)
            order = {"up to 3x": 0, "3x to 6x": 1, "6x to 12x": 2, "over 12x": 3, "slower than f/4": "f/5",
                     "objectives, NA below 0.2": "a", "objectives, NA 1 or more (immersion)": "objectives, NA 0.9",
                     "relay, scan and condenser lenses": "z"}  # fmt: skip
            for part in sorted(parts, key=lambda p: str(order.get(p, p))):
                lines.append(lens_row(f"&emsp;{part}", parts[part]))
    if left:
        lines.append(lens_row("**Other**", left))
    features = [
        ("even aspheres", "surfaces", "even asphere"),
        ("odd aspheres", "surfaces", "odd asphere"),
        ("conics", "surfaces", "conic"),
        ("Forbes polynomials", "surfaces", "Forbes"),
        ("freeform polynomials", "surfaces", "freeform|off-axis conic|twisted toroid"),
        ("cylinders and toroids", "surfaces", "cylinder|toroid(?!al)"),
        ("diffractive surfaces or gratings", "surfaces", "diffractive|grating"),
        ("splines and superconics", "surfaces", "spline|superconic"),
        ("gradient index", "materials", "gradient"),
        ("mirrors", "surfaces", "mirror"),
        ("tilted or decentered parts", "surfaces", "tilted"),
        ("several zoom or focus positions", "configurations", r"^([2-9]|\d\d)"),
        ("object at a finite distance", "object", "finite"),
        ("infrared, beyond 2 um", "wavelength_um", r"^([2-9]|1\d)(\.|,|$)"),
        ("extreme ultraviolet", "wavelength_um", r"^0\.0"),
    ]
    lines += ["", "| what they have | lenses |", "|---|---:|"]
    for name, column, pattern in features:
        lines.append(f"| {name} | {sum(bool(re.search(pattern, x[column])) for x in lenses):,} |")
    reading = Counter(x["reading"] for x in lenses)
    lines += [
        "",
        f"How they were read: {reading['program']:,} by a program from patent tables, "
        f"{reading['LensLibrary']} from the LensLibrary, {reading['AI'] + reading['person']} by an AI from the "
        "source.",
    ]
    return lines


# --- Results ---------------------------------------------------------------------------------


def versions():
    for package in sorted(p for p in BENCHMARKS.iterdir() if p.is_dir() and p.name != "__pycache__"):
        for version in sorted(p for p in package.iterdir() if p.is_dir()):
            if (version / "SUMMARY.md").exists():  # a package that was not run yet has none
                yield package.name, version


def results(folder, lenses):
    """Every compared value of one package version, with the header of its lens."""
    rows = []
    for path in sorted(folder.rglob("*.csv")):
        name = path.relative_to(folder).with_suffix("").as_posix()
        if name in lenses:
            rows += [(lenses[name], row) for row in load(path)]
    return rows


def share(rows):
    counts = Counter(row["status"] for _, row in rows)
    tried = counts["pass"] + counts["fail"]
    if not tried:
        return "not supported" if counts["unsupported"] else ""
    return f"{counts['pass']} of {tried}"


def result_tables(lenses):
    lenses = {x["path"]: x for x in lenses}
    titles, all_rows, lines = [], [], [
        "| package | lenses | values | match | miss | not supported | not calculated | misses caused by the package |",
        "|---|---:|---:|---:|---:|---:|---:|---:|",
    ]  # fmt: skip
    for package, folder in versions():
        rows = results(folder, lenses)
        counts = Counter(row["status"] for _, row in rows)
        causes = Counter(row["cause"] for row in load(folder / "causes.csv"))
        title = (
            f"[{NAMES.get(package, package)} {folder.name}](benchmarks/{package}/{folder.name}/SUMMARY.md)"
        )
        titles.append(title)
        all_rows.append(rows)
        cells = [
            title,
            len({lens["path"] for lens, _ in rows}),
            len(rows),
            counts["pass"],
            counts["fail"] + counts["error"],
        ]
        cells += [counts["unsupported"], counts["not calculated"], causes["package"]]
        lines.append("| " + " | ".join(map(str, cells)) + " |")
    lines += ["", "Matching values by kind of lens:", "", "| lenses with | " + " | ".join(titles) + " |"]
    lines.append("|---|" + "---|" * len(titles))
    kinds = [
        ("spheres only", lambda x: set(x["surfaces"].split(", ")) <= {"sphere", "plane"} and "gradient" not in x["materials"]),
        ("aspheres", lambda x: "asphere" in x["surfaces"] or "conic" in x["surfaces"]),
        ("several zoom or focus positions", lambda x: int(x["configurations"]) > 1),
        ("a field of 90 degrees or more", lambda x: max(numbers(x["half_field_deg"]), default=0) >= 45),
        ("cylinders or toroids", lambda x: "cylinder" in x["surfaces"]),
        ("diffractive surfaces or gratings", lambda x: re.search("diffractive|grating", x["surfaces"])),
        ("gradient index", lambda x: "gradient" in x["materials"]),
        ("mirrors", lambda x: "mirror" in x["surfaces"]),
        ("tilted or decentered parts", lambda x: "tilted" in x["surfaces"]),
        ("freeform surfaces", lambda x: "freeform" in x["surfaces"]),
    ]  # fmt: skip
    for name, test in kinds:
        cells = [share([pair for pair in rows if test(pair[0])]) for rows in all_rows]
        lines.append(f"| {name} | " + " | ".join(cells) + " |")
    return lines


def main():
    lenses = load(ROOT / "catalog" / "designs.csv")
    path = ROOT / "README.md"
    text = path.read_text(encoding="utf-8")
    for mark, lines in (("lenses", lens_tables(lenses)), ("results", result_tables(lenses))):
        body = "\n".join(lines)
        pattern = rf"(<!-- {mark} -->\n).*?(<!-- end of {mark} -->)"
        text, found = re.subn(pattern, lambda m: f"{m[1]}\n{body}\n\n{m[2]}", text, flags=re.S)
        if not found:
            raise SystemExit(f"README.md has no <!-- {mark} --> mark")
    path.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
