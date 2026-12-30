"""Zoom lens of a copying machine, 194.1 to 220 mm, 0.5 to 2 times, 4 lenses. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d7, d9
    1: (5.96, 18.91, 235.9),
    2: (5.31, 5.89, 326.99),
    3: (5.1, 1.8, 409.55),
    4: (4.96, 6.63, 477.53),
    5: (4.5, 22.1, 525.91),
}


def rows(d2, d7, d9):
    """Surfaces 1 to 9: radius, thickness, index."""
    return [
        (46.82, 7.9, 1.781),  # 1
        (124.39, d2, None),
        (-330.0, 3.0, 1.6727),
        (43.83, 8.3, None),
        (INF, 5.25, None),  # 5
        (100.18, 7.0, 1.691),
        (-108.73, d7, None),
        (261.91, 3.8, 1.5176),
        (86.15, d9, None),  # 9
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5345338A/embodiment-10")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
print(json.dumps(out))
