"""Zoom lens, 8 elements, 9.2703 to 26.19 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.46  # no value depends on it

POSITIONS = {  # d4, d8, d10, d26
    1: (0.6, 0.8, 14.379, 2.493443),
    2: (7.783, 1.488, 6.509, 2.492875),
    3: (13.68, 0.8, 1.3, 2.493033),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    16: (0.0, -0.00016225, -7.7431e-06, 6.8322e-07, -1.8974e-08),
}  # fmt: skip


def rows(d4, d8, d10, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (21.9151, 1.5, 1.84666),  # 1
        (16.0839, 0.36, None),
        (17.254, 4.8, 1.6968),
        (-3292.7723, d4, None),
        (164.4336, 0.9, 1.6968),  # 5
        (8.4875, 2.4, None),
        (-20.6943, 0.9, 1.6968),
        (29.0038, d8, None),
        (18.3911, 2.0, 1.84666),
        (-744.3524, d10, None),  # 10
        (INF, 1.5, None),
        (11.1728, 4.0, 1.79952),
        (-15.9029, 0.2, None),
        (-11.6773, 1.3, 1.76182),
        (12.4752, 2.2149, None),  # 15
        (28.0903, 4.3, 1.6968),
        (-11.4342, 1.0, None),
        (INF, 0.5, 1.51633),
        (INF, 7.9, 1.51633),
        (INF, 1.0, 1.51633),  # 20
        (INF, 5.1, 1.54771),
        (INF, 0.9, None),
        (INF, 0.7, 1.51633),
        (INF, 0.31, None),
        (INF, 0.6, 1.48749),  # 25
        (INF, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4906079A/embodiment-7")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
