"""Projection lens, 6 elements, 31.9 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (27.482, 6.4, 1.6516),  # 1
    (-193.77, 9.19, None),
    (-22.6, 0.9, 1.5927),
    (15.091, 0.87, None),
    (INF, 1.57, None),  # 5
    (-14.806, 9.1, 1.804),
    (-18.99, 0.3, None),
    (31.0, 3.76, 1.48749),
    (-36.878, 9.46, None),
    (26.731, 1.94, 1.76182),  # 10
    (17.847, 0.44, None),
    (20.43, 6.62, 1.497),
    (-46.369, 1.48, None),
    (INF, 20.0, 1.58913),
    (INF, 6.0, None),  # 15
    (INF, 1.1, 1.51823),
    (INF, 3.95, None),
    (INF, 0.0, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11209632B2/example-6")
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
