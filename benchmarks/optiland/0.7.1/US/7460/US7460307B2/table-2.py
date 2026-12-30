"""Projection lens, 9 elements, 8.81 mm, f/2.34. Optiland 0.7.1.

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
    3: (27.7686, 5.38419e-06, -1.59833e-08, 1.68962e-11, -9.99602e-15),
    4: (-1.3507, 1.10062e-05, -3.01253e-08, -2.07365e-11, 3.67751e-14),
    11: (-0.7178, -0.000110172, 5.28612e-07, -3.62993e-09, 2.15369e-11),
    12: (-8.966, -5.69466e-05, 5.17429e-07, -1.37044e-09, 7.02016e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (49.66, 3.0, 1.58913),  # 1
    (25.254, 12.98, None),
    (168.753, 6.0, 1.525),
    (17.253, 69.57, None),
    (25.952, 2.48, 1.72825),  # 5
    (267.42, 1.7, None),
    (INF, 12.18, None),
    (-30.732, 1.0, 1.8045),
    (38.888, 5.35, 1.497),
    (-21.306, 1.2, None),  # 10
    (-27.254, 3.0, 1.525),
    (-38.151, 0.2, None),
    (-49.483, 1.2, 1.80518),
    (48.962, 6.25, 1.497),
    (-24.213, 0.2, None),  # 15
    (68.036, 7.4, 1.48749),
    (-22.452, 0.9, None),
    (INF, 30.0, 1.51633),
    (INF, 9.50095, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7460307B2/table-2")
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
