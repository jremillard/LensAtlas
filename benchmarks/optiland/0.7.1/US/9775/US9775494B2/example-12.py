"""Endoscope objective, 4 elements, 1 mm, f/4.68. Optiland 0.7.1.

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
    (INF, 0.7148, 1.883),  # 1
    (1.636, 1.2338, None),
    (INF, 0.7148, 1.51633),
    (INF, 0.0715, None),
    (INF, 4.1406, 1.883),  # 5
    (INF, 0.0, None),
    (INF, 0.2616, None),
    (5.733, 0.9374, 1.7859),
    (-4.5891, 0.1072, None),
    (INF, 1.0722, 1.521),  # 10
    (INF, 0.143, None),
    (3.3805, 1.9484, 1.72916),
    (-1.6935, 0.5361, 1.92286),
    (-14.9347, 0.6272, None),
    (INF, 0.6255, 1.883),  # 15
    (INF, 0.0179, 1.513),
    (INF, 0.7148, 1.61062),
    (INF, -0.037769, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9775494B2/example-12")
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
