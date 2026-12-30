"""Wide-angle lens, 6 elements, 1.28 mm, f/2.404. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.064  # no value depends on it

ROWS = [  # radius, thickness, index
    (14.5023, 1.0, 1.6516),  # 1
    (2.875, 3.511, None),
    (-47.1155, 1.0, 1.62041),
    (2.7853, 2.448, None),
    (31.8922, 2.6, 1.80518),  # 5
    (-4.9596, 1.45, None),
    (INF, 0.99, None),
    (-13.4649, 1.0, 1.80518),
    (2.587, 3.2, 1.62041),
    (-4.5451, 0.2, None),  # 10
    (6.4859, 2.6, 1.48749),
    (-7.0124, 1.5, None),
    (INF, 2.0, 1.51633),
    (INF, 0.5, None),
    (INF, 0.5, 1.51633),  # 15
    (INF, 0.5, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7633688B2/example-2")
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
