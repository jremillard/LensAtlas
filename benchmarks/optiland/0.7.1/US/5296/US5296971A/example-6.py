"""Endoscope objective, 4 elements, 1 mm, f/3.9. Optiland 0.7.1.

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
    (INF, 0.3237, 1.883),  # 1
    (0.7979, 0.7274, None),
    (2.382, 1.7041, 1.8044),
    (-1.9175, 0.0852, None),
    (INF, 0.3407, 1.52287),  # 5
    (INF, 0.0256, None),
    (INF, 0.5281, 1.52),
    (INF, 0.0848, None),
    (1.6485, 0.707, 1.60311),
    (-0.9674, 0.2534, 1.84666),  # 10
    (-5.6583, 0.3833, None),
    (INF, 0.3407, 1.52287),
    (INF, 0.2165, None),
    (INF, 0.8518, 1.51633),
    (INF, -0.084033, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5296971A/example-6")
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
