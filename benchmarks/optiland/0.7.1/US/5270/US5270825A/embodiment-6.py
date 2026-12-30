"""Telephoto lens, 4 elements, 1 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 0.0263, None),  # 1
    (INF, 0.0876, 1.51633),
    (INF, 0.1926, None),
    (INF, 0.0876, 1.51633),
    (INF, 0.0963, None),  # 5
    (0.6241, 0.1734, 1.7859),
    (-1.9996, 0.0438, None),
    (-0.8841, 0.07, 1.78472),
    (0.6177, 0.0832, None),
    (-5.4879, 0.1165, 1.883),  # 10
    (-1.0629, 0.0394, None),
    (-29.7088, 0.0787, 1.697),
    (-0.9127, 0.757138, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5270825A/embodiment-6")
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
