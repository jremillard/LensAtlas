"""Zoom lens, 5 elements, 5.95 to 17.05 mm, f/3.15 to 5.39. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.3  # no value depends on it

POSITIONS = {  # d4, d9
    1: (12.66, 8.95),
    2: (5.55, 12.66),
    3: (1.37, 18.92),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.704, 0.00020191, -1.9189e-07, 1.2031e-08, -7.4178e-10),
    6: (-3.132, 0.00333055, -4.83274e-05, -3.28992e-06, 4.12519e-07),
    9: (-10.671, 0.00203797, 0.000337686, -4.96072e-05, 5.80349e-06),
}  # fmt: skip


def rows(d4, d9):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (37.691, 1.2, 1.80495),  # 1
        (4.362, 2.33, None),
        (8.294, 1.62, 1.84666),
        (16.326, d4, None),
        (INF, -0.26, None),  # 5
        (4.623, 4.23, 1.51603),
        (100.0, 1.09, 1.8081),
        (8.719, 1.13, 1.51603),
        (-25.844, d9, None),
        (INF, 0.76, 1.54771),  # 10
        (INF, 0.5, None),
        (INF, 0.5, 1.51633),
        (INF, 0.37, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7405889B2/example-9")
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
