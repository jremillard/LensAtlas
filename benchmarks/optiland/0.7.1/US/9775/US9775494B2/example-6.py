"""Endoscope objective, 4 elements, 1 mm, f/3.92. Optiland 0.7.1.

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
    (INF, 0.6039, 1.883),  # 1
    (1.3977, 0.9902, None),
    (INF, 0.6039, 1.51633),
    (INF, 0.0604, None),
    (INF, 3.4984, 1.883),  # 5
    (INF, 0.0, None),
    (INF, 0.2202, None),
    (4.1101, 1.3586, 1.755),
    (-4.1101, 0.0906, None),
    (INF, 0.9059, 1.521),  # 10
    (INF, 0.1208, None),
    (2.4546, 1.6388, 1.58913),
    (-1.6488, 0.453, 1.92286),
    (-15.7302, 0.6285, None),
    (INF, 0.5285, 1.51633),  # 15
    (INF, 0.0151, 1.513),
    (INF, 0.6039, 1.61062),
    (INF, -0.044754, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9775494B2/example-6")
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
