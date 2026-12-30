"""Zoom lens, 12 elements, 1.8 to 145.27 mm, f/2.03 to 5.92. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.09  # no value depends on it

POSITIONS = {  # d5, d13, d20, d23, d25
    1: (0.67, 30.66, 6.6, 8.14, 0.99941),
    2: (23.07, 8.26, 1.15, 13.59, 0.99323),
    3: (28.67, 2.66, 12.5, 2.24, 0.91812),
}

ASPHERES = {  # surface: K, A4, A6, A8
    15: (-1.03304, 0.000299962, -4.03075e-06, -7.03057e-08),
    16: (1.20423, 0.000711903, -3.7259e-06, 0.0),
    21: (6.4561, 4.48579e-06, 5.906e-07, 0.0),
}  # fmt: skip


def rows(d5, d13, d20, d23, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (45.294, 1.0, 1.90366),  # 1
        (23.531, 6.44, 1.497),
        (-174.893, 0.15, None),
        (21.844, 3.6, 1.6516),
        (77.366, d5, None),  # 5
        (18.186, 0.5, 2.00069),
        (4.21, 1.6, None),
        (-9.854, 0.5, 1.883),
        (-74.871, 0.32, None),
        (-19.629, 0.5, 1.72916),  # 10
        (6.637, 0.25, None),
        (7.742, 1.3, 1.92286),
        (-36.129, d13, None),
        (INF, 0.15, None),
        (18.809, 2.35, 1.58313),  # 15
        (-9.289, 1.32, None),
        (-7.186, 0.55, 1.883),
        (23.921, 0.2, None),
        (18.395, 2.13, 1.59282),
        (-8.279, d20, None),  # 20
        (40.296, 2.5, 1.6935),
        (-5.591, 0.5, 1.91082),
        (-10.743, d23, None),
        (INF, 2.1, 1.51633),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8503101B2/table-2")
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
