"""Zoom lens, 6 elements, 39.1 to 58 mm, f/4.66 to 6.91. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d13
    1: (7.58, 13.068415),
    2: (5.71, 18.607941),
    3: (2.94, 30.786454),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, 3.441e-05, 5.133e-07, -6.64e-09, 7.402e-11),
}  # fmt: skip


def rows(d9, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (13.24, 1.9, 1.57098),  # 1
        (262.2, 0.73, None),
        (-17.3, 1.2, 1.834),
        (25.06, 1.13, None),
        (181.14, 4.09, 1.51633),  # 5
        (-14.31, 0.15, None),
        (74.58, 2.15, 1.58312),
        (-22.6, 1.3, None),
        (INF, d9, None),
        (-30.93, 1.8, 1.58306),  # 10
        (-25.21, 6.39, None),
        (-11.19, 1.2, 1.69679),
        (-54.85, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5798873A/example-5")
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
