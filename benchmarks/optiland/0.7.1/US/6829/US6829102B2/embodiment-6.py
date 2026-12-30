"""Zoom lens, 8 elements, 5.97 to 16.88 mm, f/2.61 to 4.42. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.3  # no value depends on it

POSITIONS = {  # d6, d14, d16, d18
    1: (19.937, 2.091, 5.563, 1.017544),
    2: (8.1256, 8.138, 5.198, 1.026388),
    3: (1.653, 19.386, 3.061, 1.046135),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    4: (0.0, -0.000411852, -7.53431e-06, 3.58811e-07, -2.36179e-08, 4.9707e-10, -3.39446e-13, -1.55371e-13, 1.33056e-15),
    8: (0.0, -0.000110542, -1.34623e-06, 6.33679e-08, -2.84499e-09, 0.0, 0.0, 0.0, 0.0),
    14: (0.0, 5.47595e-05, 1.53645e-06, -4.2502e-08, -4.03161e-10, 0.0, 0.0, 0.0, 0.0),
    15: (0.0, -3.18733e-05, 3.50103e-06, -1.56928e-07, 3.11523e-09, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d14, d16, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (74.836, 1.2, 1.7587),  # 1
        (10.02, 1.22, None),
        (16.383, 1.2, 1.7433),
        (6.929, 3.34, None),
        (16.161, 2.49, 1.713),  # 5
        (-3217.674, d6, None),
        (INF, 1.0, None),
        (8.898, 1.88, 1.7082),
        (65.034, 2.75, None),
        (12.017, 1.0, 1.8461),  # 10
        (5.087, 1.76, 1.4923),
        (9.649, 0.56, None),
        (58.829, 1.95, 1.5891),
        (-21.754, d14, None),
        (16.096, 1.77, 1.5891),  # 15
        (48.721, d16, None),
        (INF, 3.33, 1.5168),
        (INF, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6829102B2/embodiment-6")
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
