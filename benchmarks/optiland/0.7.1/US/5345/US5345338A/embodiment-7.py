"""Zoom lens of a copying machine, 185.5 to 210 mm, 0.5 to 2 times, 4 lenses. Optiland 0.7.1.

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

POSITIONS = {  # d2, d5, d7, d9
    1: (5.86, 6.55, 17.54, 227.55),
    2: (5.21, 5.37, 5.67, 312.35),
    3: (5.0, 5.0, 1.9, 390.37),
    4: (5.0, 5.28, 6.29, 455.75),
    5: (5.0, 6.17, 20.17, 503.79),
}


def rows(d2, d5, d7, d9):
    """Surfaces 1 to 9: radius, thickness, index."""
    return [
        (45.05, 7.5, 1.781),  # 1
        (123.69, d2, None),
        (-315.0, 2.8, 1.683),
        (42.65, 7.9, None),
        (INF, d5, None),  # 5
        (100.13, 7.0, 1.691),
        (-104.94, d7, None),
        (250.0, 3.5, 1.5173),
        (86.25, d9, None),  # 9
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5345338A/embodiment-7")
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
