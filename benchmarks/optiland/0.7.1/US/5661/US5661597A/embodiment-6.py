"""Binocular objective with steadied picture, 4 elements, 250 mm, f/5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (93.223, 10.13, 1.497),  # 1
    (-68.583, 0.09, None),
    (-69.426, 4.1, 1.60311),
    (-370.856, 32.32, None),
    (73.172, 3.68, 1.60311),  # 5
    (138.552, 13.27, None),
    (101.885, 2.0, 1.6393),
    (45.875, 45.08, None),
    (INF, 1.6, 1.51633),
    (INF, 3.3, 1.4165),  # 10
    (INF, 1.6, 1.51633),
    (INF, 10.0, None),
    (INF, 120.0, 1.62004),
    (INF, 20.84291, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5661597A/embodiment-6")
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
