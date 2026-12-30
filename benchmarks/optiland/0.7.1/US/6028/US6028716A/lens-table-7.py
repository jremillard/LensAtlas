"""Zoom lens, 10 elements, 28.87 to 100.96 mm, f/4.33 to 9.06. Optiland 0.7.1.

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

POSITIONS = {  # d2, d4, d8, d11, d13, d19
    1: (2.6, 8.13, 3.11, 3.14, 7.9, 5.16338),
    2: (1.78, 6.0, 5.62, 5.32, 2.07, 27.009918),
    3: (3.17, 0.99, 6.81, 7.05, 0.99, 56.638159),
}

ASPHERES = {  # surface: K, A4, A6, A8
    4: (0.2354, -1.566e-05, -5.4231e-08, -1.294e-10),
    10: (3.68674, -6.371e-05, -3.434e-07, -1.145e-08),
    13: (-2.8642, -9.38e-05, 2.964e-07, -8.088e-10),
}  # fmt: skip


def rows(d2, d4, d8, d11, d13, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (53.62, 2.4, 1.84665),  # 1
        (2359.07, d2, None),
        (-47.19, 1.2, 1.6779),
        (20.14, d4, None),
        (15.03, 1.8, 1.80609),  # 5
        (17.51, 3.3, 1.58913),
        (-18.42, 1.0, 1.84665),
        (-37.77, d8, None),
        (INF, 2.0, None),
        (-19.59, 1.2, 1.80518),  # 10
        (-103.12, d11, None),
        (158.88, 4.9, 1.73077),
        (-14.29, d13, None),
        (-74.61, 1.2, 1.77249),
        (48.59, 2.93, None),  # 15
        (62.86, 2.5, 1.69894),
        (155.09, 4.03, None),
        (-30.71, 1.5, 1.74319),
        (-2469.17, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6028716A/lens-table-7")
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
