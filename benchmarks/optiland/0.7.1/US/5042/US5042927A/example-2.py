"""Zoom lens, 11 elements, 82.8 to 193.01 mm. Optiland 0.7.1.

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

POSITIONS = {  # d4, d7, d10, d13, d18
    1: (1.86, 28.14, 0.45, 15.51, 39.98961),
    2: (25.29, 14.12, 13.11, 8.62, 43.74491),
    3: (39.16, 4.31, 18.3, 0.85, 53.30208),
}


def rows(d4, d7, d10, d13, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (47.0, 1.8, 1.80518),  # 1
        (35.83, 0.33, None),
        (38.06, 5.0, 1.60311),
        (635.05, d4, None),
        (-48.21, 1.0, 1.834),  # 5
        (26.07, 2.8, 1.84666),
        (454.86, d7, None),
        (111.79, 1.0, 1.84666),
        (32.21, 4.9, 1.60311),
        (-36.41, d10, None),  # 10
        (27.44, 4.6, 1.51118),
        (-52.08, 1.0, 1.70154),
        (476.11, d13, None),
        (-174.26, 1.0, 1.7725),
        (27.3, 3.9, 1.69895),  # 15
        (-28.43, 1.33, None),
        (-27.74, 1.1, 1.83481),
        (38.84, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5042927A/example-2")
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
