"""Zoom lens, 13 elements, 0.43 to 2.03 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17
EPD = 0.021  # no value depends on it

POSITIONS = {  # d8, d13, d15, d25
    1: (0.04, 1.09, 0.1, 0.7434152),
    2: (0.69, 0.32, 0.22, 0.7453604),
    3: (1.03, 0.14, 0.06, 0.7417328),
}


def rows(d8, d13, d15, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (6.308, 0.07, 1.805),  # 1
        (1.976, 0.06, None),
        (2.082, 0.26, 1.62),
        (INF, 0.01, None),
        (2.341, 0.15, 1.623),  # 5
        (4.961, 0.01, None),
        (1.805, 0.22, 1.623),
        (12.664, d8, None),
        (5.981, 0.05, 1.658),
        (0.567, 0.16, None),  # 10
        (-1.086, 0.05, 1.669),
        (0.652, 0.15, 1.805),
        (7.039, d13, None),
        (-0.639, 0.05, 1.624),
        (-1.288, d15, None),  # 15
        (1.097, 0.1, 1.691),
        (-3.661, 0.46, None),
        (2.052, 0.1, 1.62),
        (-2.052, 0.01, None),
        (0.686, 0.13, 1.717),  # 20
        (26.527, 0.04, None),
        (-0.848, 0.16, 1.785),
        (0.535, 0.18, None),
        (1.614, 0.19, 1.72),
        (-0.639, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4110005A/table-b-objective")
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
print(json.dumps(out))
