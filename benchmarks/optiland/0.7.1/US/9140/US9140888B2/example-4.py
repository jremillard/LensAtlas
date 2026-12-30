"""Endoscope objective, 5 elements, 1 mm, f/5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (5.405, 0.51, 1.883),  # 1
    (0.897, 0.689, None),
    (INF, 0.921, 1.92286),
    (-4.052, 0.056, None),
    (INF, 0.086, None),  # 5
    (-2.691, 1.319, 1.7725),
    (-1.518, 0.138, None),
    (4.086, 0.324, 1.92286),
    (1.5, 1.405, 1.6968),
    (-3.455, 0.949, None),  # 10
    (INF, 1.081, 1.51633),
    (INF, 0.324, 1.51),
    (INF, -0.033974, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9140888B2/example-4")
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
