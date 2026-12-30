"""Infrared camera lens, 100 mm F/1.1, 56 degrees. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (106.07, 12.0, 1.7963),  # 1
    (313.83, 9.1, None),
    (-289.43, 7.0, 1.4329),
    (150.88, 14.1, None),
    (-128.55, 6.5, 1.4329),  # 5
    (130.71, 9.0, None),
    (1886.94, 12.0, 1.7963),
    (-154.77, 0.2, None),
    (111.32, 20.0, 1.7963),
    (INF, 45.1, None),  # 10
    (146.75, 24.0, 1.7963),
    (-205.99, 6.8, None),
    (-111.58, 7.6, 1.4329),
    (199.37, 14.7, None),
    (INF, 6.4, 1.4329),  # 15
    (INF, 6.379097, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4738496A/table-1")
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
