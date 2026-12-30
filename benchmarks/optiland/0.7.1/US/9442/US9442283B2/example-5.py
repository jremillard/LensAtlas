"""Endoscope objective, 5 elements, 1.0006 mm, f/3.21. Optiland 0.7.1.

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
    (49.0707, 0.29, 1.88299),  # 1
    (5.6821, 0.29, 1.497),
    (0.8153, 0.2, None),
    (INF, 0.0, None),
    (-5.9257, 1.19, 1.755),  # 5
    (-0.9283, 0.15, None),
    (9.8659, 0.74, 1.83481),
    (-0.9477, 0.29, 2.00272),
    (-2.3555, 0.21, None),
    (INF, 2.13, 1.88299),  # 10
    (INF, 0.01, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9442283B2/example-5")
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
