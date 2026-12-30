"""Camera lens, 6 elements, 8.288 mm, f/2.84. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.41  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (1.928, -0.00293456, 7.98693e-05, -1.41098e-05, 1.02597e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (98.943, 0.55, 1.51633),  # 1
    (6.459, 1.63, None),
    (11.609, 1.43, 2.0033),
    (-35.108, 0.6, None),
    (INF, 0.4, None),  # 5
    (4.858, 1.95, 1.816),
    (-3.964, 0.01, 1.56384),
    (-3.964, 0.5, 1.80518),
    (3.378, 2.43, None),
    (-36.446, 4.01, 1.8061),  # 10
    (-5.253, 3.03, None),
    (INF, 1.0, 1.51633),
    (INF, 0.49, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7440196B2/example-5")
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
