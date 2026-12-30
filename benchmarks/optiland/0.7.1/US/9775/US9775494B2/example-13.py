"""Endoscope objective, 4 elements, 1 mm, f/4.29. Optiland 0.7.1.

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
    (INF, 0.5257, 1.883),  # 1
    (1.3088, 0.7804, None),
    (INF, 0.5257, 1.51633),
    (INF, 0.0526, None),
    (INF, 3.045, 1.8061),  # 5
    (INF, 0.0, None),
    (INF, 0.0848, None),
    (3.741, 1.1367, 1.755),
    (-3.5359, 0.0789, None),
    (INF, 0.7885, 1.521),  # 10
    (INF, 0.1051, None),
    (2.3989, 1.5316, 1.58913),
    (-1.2564, 0.4164, 1.8081),
    (-33.5075, 0.6417, None),
    (INF, 0.46, 1.51633),  # 15
    (INF, 0.0131, 1.513),
    (INF, 0.5257, 1.61062),
    (INF, -0.051617, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9775494B2/example-13")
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
