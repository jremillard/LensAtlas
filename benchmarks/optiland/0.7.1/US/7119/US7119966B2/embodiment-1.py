"""Wide projector lens 11.61 mm, embodiment 1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.58  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 2.35775e-05, -3.85714e-08, 5.14722e-11, -2.14256e-14),
    2: (0.0, 1.87132e-05, -6.03735e-08, 1.18156e-10, -9.0021e-14),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (176.21, 4.0, 1.4918),  # 1
    (49.914, 5.39, None),
    (42.878, 2.8, 1.58913),
    (15.318, 10.42, None),
    (-70.231, 2.4, 1.48749),  # 5
    (18.492, 2.06, None),
    (20.437, 5.45, 1.7495),
    (-4480.022, 4.84, None),
    (22.762, 1.8, 1.58913),
    (11.259, 2.84, None),  # 10
    (16.79, 2.74, 1.78472),
    (41.647, 4.06, None),
    (INF, 0.44, None),
    (-108.605, 10.0, 1.48749),
    (-15.904, 1.72, None),  # 15
    (-18.371, 1.9, 1.84666),
    (24.354, 7.77, 1.497),
    (-20.843, 0.25, None),
    (53.385, 6.46, 1.497),
    (-36.713, 0.2, None),  # 20
    (64.207, 4.38, 1.84666),
    (-103.247, 3.5, None),
    (INF, 26.0, 1.5168),
    (INF, 1.0, None),
    (INF, 3.0, 1.48749),  # 25
    (INF, 2.67, None),  # 26
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7119966B2/embodiment-1")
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
