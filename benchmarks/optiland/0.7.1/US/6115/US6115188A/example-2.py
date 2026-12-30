"""Telephoto lens, 16 elements, 294.17 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (127.473, 17.0, 1.43387),  # 1
    (-307.517, 10.73, None),
    (99.685, 11.3, 1.496999),
    (643.99, 5.85, None),
    (-304.401, 4.5, 1.772499),  # 5
    (121.012, 0.15, None),
    (83.253, 14.0, 1.496999),
    (-619.135, 0.15, None),
    (52.533, 5.8, 1.60342),
    (42.498, 32.7, None),  # 10
    (1185.504, 3.76, 1.846659),
    (-164.476, 0.0, None),
    (-164.476, 2.2, 1.834807),
    (98.692, 47.87, None),
    (INF, 6.05, None),  # 15
    (70.883, 1.8, 1.846659),
    (29.52, 8.4, 1.785896),
    (-767.243, 0.95, None),
    (78.009, 4.87, 1.846659),
    (-87.548, 1.65, 1.696797),  # 20
    (33.742, 4.84, None),
    (-85.087, 1.6, 1.834807),
    (59.332, 2.16, None),
    (97.295, 8.0, 1.749497),
    (-38.518, 1.8, 1.805181),  # 25
    (-182.752, 0.15, None),
    (53.888, 5.4, 1.51633),
    (-1394.217, 10.0, None),
    (INF, 2.0, 1.51633),
    (INF, 53.973193, None),  # 30
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6115188A/example-2")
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
