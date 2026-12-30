"""Zoom lens, 6 elements, 25 to 50 mm, f/4.3 to 8.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d13
    1: (5.54, 7.139667),
    2: (3.36, 13.774488),
    3: (0.74, 29.714838),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    7: (0.0, 0.000263873, 4.48995e-06, -1.29629e-07, 4.62027e-09, 0.0),
    10: (0.0, 0.000166391, -3.22654e-06, 3.50878e-07, -1.05961e-08, 1.20214e-10),
}  # fmt: skip


def rows(d9, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (10.754, 1.25, 1.60342),  # 1
        (16.682, 1.17, None),
        (-14.364, 0.85, 1.84666),
        (-39.502, 0.85, None),
        (INF, 1.35, None),  # 5
        (-36.347, 1.25, 1.58306),
        (-43.537, 0.3, None),
        (18.465, 2.6, 1.522494),
        (-10.595, d9, None),
        (-26.582, 1.85, 1.58306),  # 10
        (-20.283, 4.37, None),
        (-7.442, 1.05, 1.772499),
        (-29.355, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6384986B1/example-7")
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
