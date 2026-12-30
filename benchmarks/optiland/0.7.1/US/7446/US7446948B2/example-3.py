"""Zoom lens, 3 elements, 3.6 to 7.2 mm, f/2.8 to 4.18. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.18  # no value depends on it

POSITIONS = {  # d2, d5, d7
    1: (3.17, 0.21, 2.98),
    2: (1.36, 0.11, 4.89),
    3: (0.88, 0.15, 5.33),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, -0.044751, 0.0044143, 0.00070371),
    2: (0.0, -0.054025, 0.0050229, 0.0019408),
    4: (-1.227, 0.0097027, 0.014144, 0.0),
    5: (0.0, 0.065584, -0.0040609, 0.0052558),
    7: (2.0411, -0.085633, 0.030959, -0.029048),
}  # fmt: skip


def rows(d2, d5, d7):
    """Surfaces 1 to 9: radius, thickness, index."""
    return [
        (170.653, 0.5, 1.52542),  # 1
        (2.807, d2, None),
        (INF, 0.0, None),
        (1.898, 1.14, 1.58313),
        (-2.872, d5, None),  # 5
        (32.126, 0.5, 1.60687),
        (1.973, d7, None),
        (INF, 0.5, 1.51633),
        (INF, 0.5, None),  # 9
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7446948B2/example-3")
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
