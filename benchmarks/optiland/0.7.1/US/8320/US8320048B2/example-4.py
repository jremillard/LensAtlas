"""Projection lens, 8 elements, 1 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12
    1: (-1.0, 0.0397027, -0.00209747, 0.000123101, -7.38833e-05, 7.41497e-06, -1.66737e-06, 7.6302e-07, -1.28059e-07, 9.06499e-09, -2.35246e-10),
    2: (-1.0, 0.0238923, 0.00495757, -0.000910329, -3.87022e-05, 4.04932e-06, 2.66523e-07, 2.64722e-07, -5.57573e-08, 3.87789e-09, -9.42789e-11),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-3.37, 1.19, 1.491),  # 1
    (-7.366, 4.14, None),
    (68.327, 0.46, 1.804),
    (3.461, 8.27, None),
    (16.618, 2.05, 1.8081),  # 5
    (-3.406, 0.01, None),
    (-3.268, 0.65, 1.8348),
    (2.235, 1.24, 1.5174),
    (-6.55, 1.79, None),
    (13.392, 1.53, 1.497),  # 10
    (-3.893, 0.11, None),
    (9.062, 0.33, 1.8467),
    (2.918, 1.84, 1.5891),
    (-10.177, 5.49, None),
    (INF, 0.35, 1.4875),  # 15
    (INF, -0.001288178, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8320048B2/example-4")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
