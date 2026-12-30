"""Zoom lens, 5 elements, 3.8 to 10.9 mm, f/2.5 to 4.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.19  # no value depends on it

POSITIONS = {  # d4, d9, d11, d13
    1: (8.334, 0.5, 2.139, 0.6821094),
    2: (3.773, 6.7, 0.5, 0.6423769),
    3: (0.504, 9.469, 0.999, 0.6524967),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.00152, -3.98e-05, -2.33e-07, 2.09e-08),
    2: (0.0, -0.00104, 0.000178, -3.38e-06, -6.21e-07),
    3: (0.0, -0.00168, 0.000127, 2.89e-06, -8.36e-08),
    4: (0.0, -0.00121, 8.39e-05, 3.8e-06, 3.72e-07),
    6: (0.0, -0.00553, -0.000716, 7.08e-05, -5.77e-05),
    7: (0.0, 0.0158, 0.000734, -0.000591, 5.24e-05),
    8: (0.0, 0.0657, -0.00443, -0.000337, 0.000315),
    9: (0.0, 0.0371, 0.000223, -0.000449, 0.000111),
    10: (0.0, -0.000508, -0.000219, 8.47e-05, -3.17e-06),
    11: (0.0, 0.000627, -0.000935, 0.000196, -6.45e-06),
}  # fmt: skip


def rows(d4, d9, d11, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (-27.645, 0.8, 1.53048),  # 1
        (4.117, 1.443, None),
        (6.24, 2.659, 1.5834),
        (14.931, d4, None),
        (INF, 0.0, None),  # 5
        (2.884, 1.517, 1.53048),
        (-3.126, 0.5, None),
        (-2.106, 1.465, 1.5834),
        (26.73, d9, None),
        (10.608, 1.994, 1.53048),  # 10
        (-8.902, d11, None),
        (INF, 1.0, 1.5168),
        (INF, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7145732B2/example-6")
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
