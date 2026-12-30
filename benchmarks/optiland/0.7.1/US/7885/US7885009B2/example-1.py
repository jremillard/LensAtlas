"""Projection lens, 4 elements, 10.6 mm, f/3.01. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.53  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, -0.00010511, -2.0677e-06, 8.9228e-08, 6.6687e-10),
    10: (0.0, 2.4747e-06, -2.0036e-06, 8.4753e-10, 3.0023e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (35.292, 1.587, 1.8467),  # 1
    (-57.959, 1.6, None),
    (INF, 1.573, None),
    (INF, 2.71, None),
    (-4.598, 0.6, 1.8467),  # 5
    (-176.127, 0.369, None),
    (-15.853, 3.356, 1.7292),
    (-5.538, 0.2, None),
    (12.719, 3.735, 1.7292),
    (-27.956, 1.12, None),  # 10
    (INF, 11.5, 1.9037),
    (INF, 1.5, None),
    (INF, 2.1, 1.5163),
    (INF, -0.001026355, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7885009B2/example-1")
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
