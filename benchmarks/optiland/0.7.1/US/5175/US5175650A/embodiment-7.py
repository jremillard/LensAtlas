"""Endoscope objective, 4 elements, 1 mm, f/6.07. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 0.4484, 1.51633),  # 1
    (0.6543, 0.3906, None),
    (INF, 0.9268, 1.51633),
    (INF, 0.1504, None),
    (-2.594, 0.7961, 1.883),  # 5
    (-1.3698, 0.1495, None),
    (2.8985, 0.5105, 1.84666),
    (1.2075, 1.3163, 1.58913),
    (-1.9538, 0.1495, None),
    (INF, 0.5232, 1.51633),  # 10
    (INF, 0.4683, None),
    (INF, 1.4948, 1.51633),
    (INF, -0.070618, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5175650A/embodiment-7")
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
