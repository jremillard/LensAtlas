"""Projection lens, 7 elements, 1 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (69.2638, 0.2828, 1.80401),  # 1
    (-7.0229, 0.6759, None),
    (2.0057, 0.2463, 1.92287),
    (INF, 0.0356, None),
    (-5.3721, 0.0912, 1.83481),  # 5
    (0.6388, 0.8173, None),
    (INF, 0.5884, None),
    (-6.6759, 0.1633, 1.92287),
    (5.7562, 0.0337, None),
    (INF, 0.3466, 1.497),  # 10
    (-1.2864, 0.0456, None),
    (7.5764, 0.4086, 1.497),
    (-1.9242, 0.0274, None),
    (2.6849, 0.3192, 1.58913),
    (-6.0855, 0.3095, None),  # 15
    (INF, 1.7787, 1.63854),
    (INF, 0.4968, None),
    (INF, 0.1003, 1.51633),
    (INF, 0.0656, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10310239B2/example-1")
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
