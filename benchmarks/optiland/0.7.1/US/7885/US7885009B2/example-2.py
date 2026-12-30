"""Projection lens, 4 elements, 5.9 mm, f/2.51. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.3  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, 0.00045316, -4.1082e-05, 7.8541e-07, 2.1112e-08),
    10: (0.0, 0.0018052, -7.7546e-05, 9.3483e-07, 7.3722e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (27.052, 1.398, 1.9037),  # 1
    (-25.369, 0.45, None),
    (INF, 0.786, None),
    (INF, 1.524, None),
    (-2.912, 0.6, 1.8467),  # 5
    (-106.271, 0.099, None),
    (-40.124, 2.745, 1.7292),
    (-3.869, 0.1, None),
    (7.115, 2.896, 1.7292),
    (-51.845, 5.286, None),  # 10
    (INF, -0.0008774937, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7885009B2/example-2")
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
