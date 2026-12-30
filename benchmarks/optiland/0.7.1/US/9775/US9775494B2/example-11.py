"""Endoscope objective, 4 elements, 1 mm, f/4.69. Optiland 0.7.1.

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
    (INF, 0.7151, 1.883),  # 1
    (1.6305, 1.2317, None),
    (INF, 0.7151, 1.51633),
    (INF, 0.0715, None),
    (INF, 4.1421, 1.883),  # 5
    (INF, 0.0, None),
    (INF, 0.2647, None),
    (5.3567, 1.002, 1.755),
    (-4.4586, 0.1073, None),
    (INF, 1.0726, 1.521),  # 10
    (INF, 0.143, None),
    (3.4196, 1.9581, 1.72916),
    (-1.6984, 0.5363, 1.92286),
    (-15.0024, 0.6204, None),
    (INF, 0.6257, 1.883),  # 15
    (INF, 0.0179, 1.513),
    (INF, 0.7151, 1.61062),
    (INF, -0.037783, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9775494B2/example-11")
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
