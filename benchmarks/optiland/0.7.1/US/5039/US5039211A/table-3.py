"""Zoom lens, 12 elements, 100 to 300 mm, f/5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d13, d21
    1: (7.709, 44.64, 7.309, 62.47967),
    2: (33.679, 34.158, 4.321, 62.47845),
    3: (46.594, 23.707, 4.777, 62.47969),
    4: (54.307, 13.316, 7.474, 62.47863),
    5: (59.428, 2.999, 11.691, 62.47964),
}


def rows(d5, d10, d13, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (292.345, 4.8, 1.48749),  # 1
        (-544.997, 0.1, None),
        (81.679, 2.4, 1.80518),
        (57.977, 8.2, 1.48749),
        (-2918.895, d5, None),  # 5
        (INF, 4.0, 1.80518),
        (-46.049, 1.6, 1.6968),
        (57.256, 4.0, None),
        (-49.454, 1.8, 1.72916),
        (-3111.125, d10, None),  # 10
        (94.417, 5.7, 1.51633),
        (-34.902, 2.0, 1.80518),
        (-65.341, d13, None),
        (40.247, 3.5, 1.48749),
        (151.872, 48.36, None),  # 15
        (53.273, 3.2, 1.72825),
        (716.932, 3.22, None),
        (-37.372, 2.0, 1.804),
        (49.181, 3.64, None),
        (48.497, 4.9, 1.51633),  # 20
        (-97.142, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5039211A/table-3")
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
print(json.dumps(out))
