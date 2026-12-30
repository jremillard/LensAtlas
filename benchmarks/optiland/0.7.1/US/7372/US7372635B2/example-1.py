"""Zoom lens, 10 elements, 6.898 to 19.67 mm, f/3.57 to 5.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.34  # no value depends on it

POSITIONS = {  # d6, d11, d12, d17, d21
    1: (0.5, 6.24, 7.21, 2.61, 3.12),
    2: (3.71, 2.99, 5.05, 5.29, 2.66),
    3: (5.73, 1.0, 1.2, 9.07, 2.67),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -8.31125e-05, -1.49859e-07, 1.31609e-07, -6.1043e-09),
    6: (0.0, -1.07939e-05, 2.74948e-06, -1.35732e-08, -3.44642e-09),
    13: (0.0, 7.10303e-06, 5.21257e-06, 8.01135e-07, -4.0737e-08),
    14: (0.0, 0.000485355, 1.71401e-05, 2.3766e-08, 0.0),
    20: (0.0, -0.000310795, 2.67988e-05, 2.65967e-08, -1.19394e-07),
    21: (0.0, -0.000420742, 3.97404e-05, 1.06118e-09, -1.23676e-07),
}  # fmt: skip


def rows(d6, d11, d12, d17, d21):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (295.026, 0.8, 1.92286),  # 1
        (11.061, 1.4, None),
        (INF, 7.4, 1.834),
        (INF, 0.15, None),
        (16.187, 2.4, 1.77377),  # 5
        (-15.754, d6, None),
        (144.141, 0.7, 1.883),
        (14.573, 1.15, None),
        (-10.681, 0.7, 1.883),
        (15.091, 1.9, 1.92286),  # 10
        (-29.145, d11, None),
        (INF, d12, None),
        (8.042, 4.01, 1.58313),
        (-22.78, 0.2, None),
        (6.659, 3.68, 1.497),  # 15
        (74.227, 0.8, 1.84666),
        (4.449, d17, None),
        (27.385, 0.8, 1.84666),
        (12.421, 0.2, None),
        (10.83, 2.5, 1.48749),  # 20
        (-12.101, d21, None),
        (INF, 0.88, 1.54771),
        (INF, 0.89, None),
        (INF, 0.5, 1.51633),
        (INF, 0.6, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7372635B2/example-1")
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
