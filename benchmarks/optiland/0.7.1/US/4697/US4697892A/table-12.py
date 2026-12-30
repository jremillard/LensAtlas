"""Projection lens for a television tube, 73.4 mm, F/1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.01, -7.26e-07, 1.09e-10, -5.08e-14, 6.31e-18),
    4: (0.01, 6.26e-07, 1.23e-10, 1.09e-13, -6.13e-17),
    5: (0.01, -7.27e-08, -9.93e-12, -8.04e-15, -2.41e-18),
    6: (0.01, 1.17e-07, 5.75e-10, -4.76e-13, 1.96e-16),
    7: (0.01, -6.42e-06, 3.26e-09, -2.02e-12, 8.39e-16),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-892.38, 8.29, 1.491),  # 1
    (5973.19, 33.88, None),
    (53.56, 20.31, 1.491),
    (2636.84, 7.86, None),
    (102.02, 13.71, 1.491),  # 5
    (-143.94, 39.81, None),
    (-37.78, 2.0, 1.491),
    (INF, 7.624129, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4697892A/table-12")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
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
