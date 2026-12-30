"""Zoom lens, 7 elements, 5.49 to 16.18 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.27  # no value depends on it

POSITIONS = {  # d4, d11, d13, d15
    1: (16.12, 3.93, 4.2, 0.947612),
    2: (5.84, 11.43, 3.82, 0.941235),
    3: (2.43, 19.83, 2.53, 0.948788),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-1.84876, 0.001105, -1.66493e-05, 5.132e-07, -2.00144e-08, 3.39222e-10),
    6: (-0.126047, -0.000289482, -9.34418e-06, 1.07843e-07, -3.76119e-08, 0.0),
}  # fmt: skip


def rows(d4, d11, d13, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (206.343, 1.4, 1.80238),  # 1
        (4.841, 1.87, None),
        (9.75, 2.0, 1.84666),
        (49.125, d4, None),
        (INF, 0.7, None),  # 5
        (4.564, 2.0, 1.7433),
        (10.675, 0.8, 1.69895),
        (3.878, 0.72, None),
        (10.459, 0.5, 1.84666),
        (6.339, 1.8, 1.60311),  # 10
        (-19.132, d11, None),
        (14.948, 1.4, 1.48749),
        (-48.563, d13, None),
        (INF, 2.82, 1.51633),
        (INF, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6822808B2/example-9")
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
