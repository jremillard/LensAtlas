"""Zoom lens, 9 elements, 5.11 to 13.45 mm, f/3.42 to 4.78. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.26  # no value depends on it

POSITIONS = {  # d6, d9, d12, d16, d18
    1: (0.2, 5.34, 3.56, 1.41, 1.5),
    2: (2.86, 2.68, 2.31, 1.31, 2.85),
    3: (5.31, 0.23, 1.0, 1.19, 4.27),
}

ASPHERES = {  # surface: K, A4, A6
    5: (-4.18, 1.58693e-05, -2.8722e-06),
    6: (2.352, -4.44588e-05, 2.77528e-06),
    10: (-1.704, 0.000409756, -3.71664e-05),
    13: (-0.999, 0.00114581, -2.99752e-05),
    16: (5.0, 0.00504987, 0.000217645),
    17: (-1.066, -0.000111979, -0.000455313),
    20: (-5.0, -0.000169785, -8.87397e-05),
}  # fmt: skip


def rows(d6, d9, d12, d16, d18):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (41.664, 0.6, 1.92286),  # 1
        (7.413, 1.27, None),
        (INF, 6.4, 1.84666),
        (INF, 0.2, None),
        (12.637, 1.43, 1.7432),  # 5
        (-13.524, d6, None),
        (-12.553, 0.5, 1.8061),
        (4.33, 1.22, 1.92286),
        (10.011, d9, None),
        (13.324, 0.66, 1.53071),  # 10
        (INF, 0.3, None),
        (INF, d12, None),
        (3.184, 2.21, 1.497),
        (-8.821, 1.11, None),
        (-60.233, 1.2, 1.82114),  # 15
        (5.286, d16, None),
        (-8.894, 0.5, 1.63493),
        (57.579, d18, None),
        (101.128, 1.39, 1.53071),
        (-8.781, 0.0, None),  # 20
        (INF, 0.2, None),
        (INF, 0.3, 1.51633),
        (INF, 1.0, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8125561B2/example-5")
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
