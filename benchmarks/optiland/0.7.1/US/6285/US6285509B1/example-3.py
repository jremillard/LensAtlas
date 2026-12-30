"""Zoom lens, 12 elements, 100 to 158.06 mm, f/2.31 to 3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d13, d15, d20, d24
    1: (38.59, 27.71, 36.45, 2.76, 26.54829),
    2: (18.32, 41.43, 29.19, 16.57, 26.54242),
    3: (3.01, 60.14, 13.35, 28.99, 26.551908),
}


def rows(d8, d13, d15, d20, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (196.239, 15.07, 1.60311),  # 1
        (-491.879, 0.55, None),
        (179.892, 4.41, 1.51633),
        (55.314, 28.35, None),
        (-74.931, 4.13, 1.51633),  # 5
        (291.815, 0.1, None),
        (131.408, 7.17, 1.80518),
        (352.793, d8, None),
        (231.211, 7.99, 1.834),
        (-221.515, 0.48, None),  # 10
        (413.645, 15.16, 1.72),
        (-55.333, 3.31, 1.76182),
        (-323.885, d13, None),
        (-98.34, 3.31, 1.48749),
        (140.889, d15, None),  # 15
        (-153.499, 19.3, 1.6968),
        (-54.452, 4.96, 1.80518),
        (-94.141, 0.83, None),
        (3043.936, 12.4, 1.63854),
        (-199.501, d20, None),  # 20
        (163.968, 17.37, 1.63854),
        (-21522.17, 25.52, None),
        (INF, 82.7, 1.51633),
        (INF, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6285509B1/example-3")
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
print(json.dumps(out))
