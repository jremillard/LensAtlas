"""Zoom lens, 6 elements, 70 to 145 mm, f/2.8 to 4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d12
    1: (75.92, 61.46739),
    2: (41.09, 71.49791),
    3: (0.5, 95.59264),
}


def rows(d4, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (-96.483, 3.8, 1.815),  # 1
        (93.362, 1.13, None),
        (94.885, 7.96, 1.674),
        (-225.454, d4, None),
        (48.984, 6.08, 1.7),  # 5
        (-350.307, 0.3, None),
        (36.342, 5.31, 1.675),
        (277.063, 0.76, None),
        (-1107.411, 12.47, 1.754),
        (22.283, 8.31, None),  # 10
        (49.921, 6.82, 1.802),
        (75.151, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4304466A/table-i")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["f_front"] = None  # this program cannot calculate it
print(json.dumps(out))
