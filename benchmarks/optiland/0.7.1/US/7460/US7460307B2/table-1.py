"""Projection lens, 9 elements, 8.81 mm, f/2.38. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.44  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (33.0106, 5.30775e-06, -1.59846e-08, 1.59763e-11, -9.85691e-15),
    4: (-1.3367, 1.13664e-05, -2.96646e-08, -1.48589e-11, 3.04707e-14),
    8: (-9.9633, 3.17019e-06, 1.0717e-08, -7.32532e-10, 6.05546e-12),
    9: (-44.1454, 4.2009e-05, 1.98716e-07, -6.57898e-10, -2.18831e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (51.964, 3.0, 1.60311),  # 1
    (25.777, 12.98, None),
    (162.101, 6.0, 1.525),
    (17.042, 69.57, None),
    (30.144, 2.48, 1.72825),  # 5
    (310.077, 1.7, None),
    (INF, 13.18, None),
    (-32.453, 3.0, 1.525),
    (-48.377, 2.54, None),
    (-40.687, 1.0, 1.8045),  # 10
    (48.157, 5.35, 1.497),
    (-21.053, 0.2, None),
    (-122.495, 1.2, 1.80518),
    (42.646, 6.25, 1.497),
    (-36.059, 0.2, None),  # 15
    (87.503, 7.4, 1.497),
    (-25.669, 0.9, None),
    (INF, 30.0, 1.51633),
    (INF, 9.100808, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7460307B2/table-1")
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
