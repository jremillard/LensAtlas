"""Endoscope objective, 7 elements, 0.38 mm, f/5.47. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.019  # no value depends on it

ROWS = [  # radius, thickness, index
    (3.149, 0.3, 2.00178),  # 1
    (0.625, 0.29, None),
    (-3.207, 0.25, 2.0033),
    (1.159, 0.5, None),
    (INF, 0.4, None),  # 5
    (-2.19, 0.5, 1.883),
    (-1.346, 0.05, None),
    (INF, 0.65, 1.64769),
    (-1.484, 0.05, None),
    (INF, 0.6, 1.51965),  # 10
    (INF, 0.05, None),
    (2.179, 0.88, 1.72916),
    (-0.966, 0.3, 1.92286),
    (1.182, 0.6, 1.883),
    (-7.929, 0.25, None),  # 15
    (INF, 0.5, 1.51633),
    (INF, 0.01, 1.51),
    (INF, 0.5, 1.51633),
    (INF, -0.02577, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8582217B2/example-4")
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
