"""Zoom lens, 7 elements, 5.15 to 19.4 mm, f/3.14 to 6.98. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.26  # no value depends on it

POSITIONS = {  # d4, d12, d14, d16
    1: (17.24, 2.69, 5.54, 0.748029),
    2: (3.68, 19.77, 3.42, 0.731448),
    3: (2.41, 24.64, 2.76, 0.729317),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.61834, 0.00140026, -1.85711e-05, 9.56155e-07, -2.06096e-08),
}  # fmt: skip


def rows(d4, d12, d14, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (37.036, 1.2, 1.68343),  # 1
        (4.5, 3.26, None),
        (8.896, 2.0, 1.84666),
        (14.947, d4, None),
        (INF, 0.7, None),  # 5
        (9.411, 1.85, 1.51633),
        (-41.935, 0.28, None),
        (6.373, 2.05, 1.603112),
        (-10.716, 2.05, 1.834),
        (5.161, 0.83, None),  # 10
        (28.615, 1.5, 1.603112),
        (-14.456, d12, None),
        (31.147, 1.25, 1.712995),
        (-28.821, d14, None),
        (INF, 0.81, 1.51633),  # 15
        (INF, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7289275B2/example-3")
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
