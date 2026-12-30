"""Zoom lens, 8 elements, 4.374 to 12.649 mm, f/2.31 to 4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.22  # no value depends on it

POSITIONS = {  # d6, d14
    1: (15.02, 1.0),
    2: (6.19, 5.8),
    3: (1.0, 13.87),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -0.000575781, -2.01153e-06, -2.60007e-07, -3.72946e-10),
    8: (0.0, -0.000280524, -1.61468e-06, -1.94898e-08, -1.27601e-10),
    15: (0.0, -0.000270433, 1.36913e-05, -6.86548e-07, 1.27612e-08),
}  # fmt: skip


def rows(d6, d14):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (20.947, 0.95, 1.6968),  # 1
        (6.794, 3.43, None),
        (25.746, 0.7, 1.7859),
        (6.745, 2.48, None),
        (13.847, 2.1, 1.80518),  # 5
        (102.749, d6, None),
        (INF, 0.7, None),
        (8.691, 3.92, 1.60311),
        (-18.462, 0.5, None),
        (9.505, 3.45, 1.61272),  # 10
        (-10.051, 0.5, 1.74077),
        (4.905, 3.42, None),
        (15.706, 1.01, 1.60342),
        (17250.422, d14, None),
        (11.303, 1.78, 1.56384),  # 15
        (-48.249, 3.94, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6819499B2/example-3")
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
