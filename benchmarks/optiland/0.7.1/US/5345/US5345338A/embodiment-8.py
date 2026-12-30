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

POSITIONS = {  # d2, d4, d5, d7, d9
    1: (4.91, 13.62, 3.15, 15.05, 230.31),
    2: (4.07, 8.37, 6.3, 5.15, 312.2),
    3: (3.8, 6.7, 7.3, 2.0, 389.13),
    4: (3.8, 7.16, 6.84, 6.56, 453.84),
    5: (3.1, 8.61, 6.51, 21.14, 502.38),
}


def rows(d2, d4, d5, d7, d9):
    """Surfaces 1 to 9: radius, thickness, index."""
    return [
        (44.77, 10.0, 1.717),  # 1
        (141.86, d2, None),
        (-257.04, 2.4, 1.6398),
        (41.83, d4, None),
        (INF, d5, None),  # 5
        (101.59, 6.3, 1.6968),
        (-108.62, d7, None),
        (250.0, 3.5, 1.5168),
        (84.03, d9, None),  # 9
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5345338A/embodiment-8")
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
