"""Zoom lens, 7 elements, 7.45 to 21.39 mm, f/3.65 to 6.81. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.37  # no value depends on it

POSITIONS = {  # d6, d14, d18
    1: (12.59, 0.5, 0.4248908),
    2: (5.36, 4.09, 0.3145256),
    3: (1.33, 9.85, 0.119816),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    8: (0.0, 0.00055712, 0.000157559, -2.57494e-05, 7.9133e-06, -1.3626e-06, 1.59556e-07, -7.72594e-09),
    9: (0.0, 0.00110145, 0.00028665, -8.14801e-05, 2.64364e-05, -4.71727e-06, 5.00281e-07, -2.15897e-08),
    13: (0.0, -0.0102054, 0.000660497, -8.11175e-05, 3.3694e-06, 0.0, 0.0, 0.0),
    14: (0.0, -0.00965548, 0.000951602, -0.000129765, 1.28659e-05, -8.70274e-07, 3.57138e-08, -6.26776e-10),
}  # fmt: skip


def rows(d6, d14, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (15.773, 1.0, 1.72824),  # 1
        (5.46, 2.27, None),
        (-23.041, 1.0, 1.6204),
        (13.489, 0.1, None),
        (9.624, 2.17, 1.80517),  # 5
        (268.499, d6, None),
        (INF, 0.3, None),
        (6.056324, 1.9, 1.49175),
        (-24.940355, 0.1, None),
        (26.419, 1.94, 1.50324),  # 10
        (-6.716, 2.12, 1.80517),
        (-36.304, 8.98, None),
        (-58.841805, 1.0, 1.52539),
        (14.724667, d14, None),
        (INF, 0.5, 1.51679),  # 15
        (INF, 0.5, None),
        (INF, 0.6, 1.51632),
        (INF, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7116490B1/table-4")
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
