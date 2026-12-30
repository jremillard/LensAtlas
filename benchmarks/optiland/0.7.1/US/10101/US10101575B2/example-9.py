"""Endoscope objective, 6 elements, 0.44 mm, f/2.99. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.022  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 0.3, 1.883),  # 1
    (0.427, 0.54, None),
    (2.638, 0.3, 1.883),
    (0.65, 0.6, 1.62004),
    (-0.729, 0.02, None),  # 5
    (INF, 0.01, None),
    (INF, 0.44, None),
    (1.562, 0.75, 1.72916),
    (-0.8, 0.2, 1.95906),
    (-2.453, 0.02, None),  # 10
    (7.876, 0.3, 1.51633),
    (-5.104, 0.06, None),
    (INF, 0.5, 1.51633),
    (INF, 0.0, 1.513),
    (INF, 0.5, 1.5051),  # 15
    (INF, -0.007842, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10101575B2/example-9")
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
