"""Projector zoom lens, 12 elements, 17 to 14.4 mm, f/2.33 to 2.15. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.72  # no value depends on it

POSITIONS = {  # d6, d11, d16, d22, d26
    1: (11.145, 3.044, 7.801, 1.634, 9.001092),
    2: (13.408, 3.754, 5.247, 1.214, 9.00104),
    3: (16.524, 4.213, 2.587, 0.3, 9.000509),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-0.86623, 1.3318e-05, -2.2378e-08, 1.0542e-10, -1.7194e-13),
}  # fmt: skip


def rows(d6, d11, d16, d22, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (47.816, 3.0, 1.5168),  # 1
        (26.318, 3.506, None),
        (26.303, 4.0, 1.5251),
        (16.0, 11.17, None),
        (61.77, 2.0, 1.5168),  # 5
        (17.606, d6, None),
        (32.644, 4.928, 1.7545),
        (-358.887, 6.69, None),
        (-52.33, 2.348, 1.48749),
        (-30.758, 5.768, None),  # 10
        (INF, d11, None),
        (-24.009, 5.135, 1.48749),
        (-12.192, 1.849, 1.7545),
        (-22.541, 0.806, None),
        (-128.086, 4.356, 1.62041),  # 15
        (-23.085, d16, None),
        (-20.194, 2.0, 1.7552),
        (145.292, 1.03, None),
        (-197.296, 5.098, 1.62041),
        (-29.752, 0.3, None),  # 20
        (97.118, 5.356, 1.744),
        (-73.886, d22, None),
        (49.476, 5.036, 1.62041),
        (-192.215, 2.0, None),
        (INF, 21.0, 1.5168),  # 25
        (INF, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6545817B2/example-1")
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
