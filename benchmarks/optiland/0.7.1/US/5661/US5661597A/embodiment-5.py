"""Binocular objective with steadied picture, 4 elements, 251 mm, f/5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (98.897, 8.9, 1.51633),  # 1
    (-105.59, 0.11, None),
    (-103.38, 2.7, 1.62004),
    (-517.655, 33.52, None),
    (56.962, 5.0, 1.60311),  # 5
    (151.335, 7.5, None),
    (139.06, 2.0, 1.65844),
    (43.334, 45.0, None),
    (INF, 1.6, 1.51633),
    (INF, 3.3, 1.4165),  # 10
    (INF, 1.6, 1.51633),
    (INF, 10.0, None),
    (INF, 120.0, 1.56883),
    (INF, 25.88326, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5661597A/embodiment-5")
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
