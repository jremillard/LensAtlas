"""Projection lens, 6 elements, 16.451 mm, f/1.440. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.82  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-36.586, 8.3859e-06, -1.25255e-07, 8.38134e-10, -6.27076e-12, 5.22779e-14, -2.63751e-16, 5.16949e-19),
    3: (-0.550533, -8.25846e-06, -1.02974e-06, 2.98989e-08, -5.96851e-10, 6.68429e-12, -3.92311e-14, 9.31637e-17),
    11: (0.0, -7.55976e-06, -3.58349e-09, 6.05734e-10, -7.72729e-13, -6.63075e-15, 1.3556e-20, -7.26887e-24),
    12: (0.0, 1.70243e-05, 4.71389e-08, 2.47509e-10, 1.81113e-12, -8.2922e-15, -2.47331e-20, -1.84534e-22),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.0, None),  # 1
    (57.54, 2.0, 1.5251),
    (10.41, 18.09031, None),
    (INF, 13.713, None),
    (67.54, 5.0, 1.9037),  # 5
    (-58.53, 13.52032, None),
    (INF, 0.5, None),
    (36.98, 6.261, 1.497),
    (-31.95, 1.0, 1.859),
    (33.83, 4.204, None),  # 10
    (-103.82, 3.541, 1.5251),
    (-26.06, 6.852, None),
    (176.92, 5.369, 1.6204),
    (-26.13, 5.0, None),
    (INF, 0.00019, None),  # 15
    (INF, 26.5, 1.5168),
    (INF, 4.51118, None),
    (INF, -0.002, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12298596B2/example-4")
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
