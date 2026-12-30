"""Telephoto lens, 14 elements, 300.023 mm, f/4.1. Optiland 0.7.1.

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

ROWS = [  # radius, thickness, index
    (190.726, 9.5, 1.43875),  # 1
    (-169.51, 1.0, None),
    (125.758, 6.7, 1.48749),
    (2432.674, 4.0, None),
    (-211.341, 3.5, 1.8061),  # 5
    (485.633, 45.0, None),
    (81.384, 6.8, 1.48749),
    (-1094.089, 0.3, None),
    (54.434, 3.0, 1.6727),
    (44.828, 22.0, None),  # 10
    (477.097, 3.0, 1.80518),
    (-263.332, 2.0, 1.6968),
    (81.665, 25.5, None),
    (69.592, 1.6, 1.84666),
    (31.391, 5.8, 1.60323),  # 15
    (-197.241, 7.0, None),
    (58.469, 4.0, 1.80518),
    (-109.373, 1.5, 1.6968),
    (26.918, 5.2, None),
    (-57.599, 1.5, 1.7725),  # 20
    (111.442, 1.5, None),
    (54.121, 7.8, 1.6968),
    (-36.944, 1.8, 1.85026),
    (-88.676, 80.004186, None),  # 24
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6618197B1/example-2")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
