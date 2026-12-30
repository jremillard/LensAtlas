"""Camera lens, 6 elements, 7.949 mm, f/2.84. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.4  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (-0.074, -0.00279189, 8.3084e-05, -3.2476e-05, 2.88031e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-20.015, 0.55, 1.51633),  # 1
    (5.443, 0.96, None),
    (17.7, 1.16, 2.0033),
    (-12.636, 0.6, None),
    (INF, 0.4, None),  # 5
    (5.442, 1.95, 1.816),
    (-4.066, 0.01, 1.56384),
    (-4.066, 0.5, 1.80518),
    (4.166, 1.86, None),
    (-8.229, 2.2, 1.8061),  # 10
    (-4.099, 5.3, None),
    (INF, 1.0, 1.51633),
    (INF, 0.5, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7440196B2/example-2")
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
