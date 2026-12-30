"""Zoom lens for a video camera, 8 elements, 7.73 to 19.65 mm, f/2.59 to 2.58. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.39  # no value depends on it

POSITIONS = {  # d4, d8, d10, d22
    1: (0.763, 0.8, 9.172, 1.1599),
    2: (5.363, 2.004, 3.369, 1.1596),
    3: (9.032, 0.804, 0.9, 1.1597),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, -0.00078146, -4.2378e-05, -6.8941e-06),
    15: (0.0, 0.00021788, 0.00021953, -0.00015642),
}  # fmt: skip


def rows(d4, d8, d10, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (12.3158, 0.9005, 1.84666),  # 1
        (9.0397, 0.17, None),
        (9.2519, 3.7, 1.6968),
        (38.9675, d4, None),
        (85162.0655, 0.7, 1.6968),  # 5
        (6.3798, 0.8452, None),
        (19.3149, 0.8, 1.617),
        (9.3413, d8, None),
        (7.5749, 1.5007, 1.84666),
        (9.8823, d10, None),  # 10
        (INF, 0.77, None),
        (4.3403, 2.765, 1.72),
        (-50.8174, 0.03, None),
        (6.2689, 0.6121, 1.80518),
        (2.5304, 0.316, None),  # 15
        (3.2764, 1.8, 1.6935),
        (4.7721, 1.3698, None),
        (INF, 1.2, 1.51633),
        (INF, 3.3, 1.54771),
        (INF, 0.375, None),  # 20
        (INF, 0.45, 1.51633),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5315438A/example-13")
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
