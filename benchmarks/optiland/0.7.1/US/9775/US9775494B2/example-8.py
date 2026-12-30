"""Endoscope objective, 4 elements, 1 mm, f/3.91. Optiland 0.7.1.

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
    (INF, 0.6025, 1.7682),  # 1
    (1.2469, 0.9706, None),
    (INF, 0.6025, 1.51633),
    (INF, 0.0603, None),
    (INF, 3.4902, 1.8061),  # 5
    (INF, 0.0, None),
    (INF, 0.2007, None),
    (4.3747, 0.8191, 1.755),
    (-3.9694, 0.0904, None),
    (INF, 0.9038, 1.521),  # 10
    (INF, 0.1205, None),
    (2.3851, 1.6115, 1.58913),
    (-1.6658, 0.4519, 1.92286),
    (-17.1437, 0.6244, None),
    (INF, 0.5272, 1.51633),  # 15
    (INF, 0.0151, 1.513),
    (INF, 0.6025, 1.61062),
    (INF, -0.044928, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9775494B2/example-8")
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
