"""Telephoto lens, 9 elements, 293.3143 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (10000.0, 6.0, 1.51633),  # 1
    (10000.0, 1.0, None),
    (131.223, 15.5, 1.43387),
    (-456.958, 0.69, None),
    (109.758, 18.23, 1.497),  # 5
    (-503.471, 3.45, None),
    (-366.505, 5.55, 1.72047),
    (272.539, 31.3, None),
    (46.737, 6.1, 1.58913),
    (41.176, 17.08, None),  # 10
    (-209.801, 6.0, 1.80518),
    (-72.597, 2.5, 1.6134),
    (84.88, 33.2, None),
    (166.488, 2.5, 1.713),
    (56.556, 8.0, 1.618),  # 15
    (-276.571, 3.0, None),
    (INF, 112.2066, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6288845B1/example-2")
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
