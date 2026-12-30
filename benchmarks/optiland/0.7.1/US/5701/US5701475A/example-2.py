"""Eyepiece, 11 mm, 50 degrees, one asphere. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.58  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0977996, 5.93159e-05, 1.04497e-06, -2.4843e-08, 1.51438e-10),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-10.932, 2.84, 1.49171),  # 1
    (-8.648, 0.2, None),
    (-108.424, 3.95, 1.49171),
    (-13.0, 0.2, None),
    (9.687, 7.45, 1.51633),  # 5
    (-20.175, 1.0, 1.84666),
    (32.275, 5.330051, None),  # 7
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5701475A/example-2")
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
