"""Endoscope objective, 4 elements, 1 mm, f/5.58. Optiland 0.7.1.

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
    (INF, 0.5824, 1.883),  # 1
    (1.3715, 0.9318, None),
    (INF, 0.5824, 1.51633),
    (INF, 0.0582, None),
    (INF, 3.3735, 1.883),  # 5
    (INF, 0.0, None),
    (INF, 0.1893, None),
    (3.9034, 1.2667, 1.755),
    (-3.9034, 0.0874, None),
    (INF, 0.8736, 1.521),  # 10
    (INF, 0.1165, None),
    (2.4271, 1.6452, 1.58913),
    (-1.5608, 0.4368, 1.92286),
    (-18.2083, 0.6471, None),
    (INF, 0.4805, 1.883),  # 15
    (INF, 0.0146, 1.513),
    (INF, 0.5824, 1.61062),
    (INF, -0.046567, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9775494B2/example-1")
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
