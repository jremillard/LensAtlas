"""Zoom lens, 15 elements, 14.69 to 53.09 mm, f/2.85 to 3.57. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 19
EPD = 0.73  # no value depends on it

POSITIONS = {  # d5, d13, d18, d19, d27
    1: (1.0, 7.94, 6.09, 10.45, 29.21),
    2: (16.33, 3.7, 1.37, 6.44, 39.43),
    3: (31.63, 1.46, 1.0, 1.0, 51.02),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    11: (0.0, -1.5917e-05, -4.1799e-08, -6.0084e-10, 9.0292e-12, -5.9555e-14),
    17: (0.0, 2.2092e-05, 6.9507e-08, -5.0225e-10, 2.0146e-12, 2.2283e-15),
    21: (0.0, 5.7666e-05, 1.9404e-08, 4.2423e-10, -5.5638e-12, 1.9633e-14),
}  # fmt: skip


def rows(d5, d13, d18, d19, d27):
    """Surfaces 1 to 34: radius, thickness, index."""
    return [
        (72.4777, 2.5, 1.78472),  # 1
        (43.7011, 5.84, 1.60311),
        (120.2886, 0.15, None),
        (50.8706, 4.15, 1.7725),
        (116.5737, d5, None),  # 5
        (48.0592, 1.79, 1.7725),
        (11.9943, 5.96, None),
        (402.0321, 1.3, 1.72916),
        (22.3938, 2.08, None),
        (499.9999, 1.5, 1.58213),  # 10
        (31.4025, 1.87, None),
        (32.5882, 3.64, 1.84666),
        (-56.5538, d13, None),
        (97.862, 1.0, 1.68893),
        (14.9639, 4.48, 1.51742),  # 15
        (-77.7981, 0.71, None),
        (-27.5251, 1.4, 1.58213),
        (-499.9997, d18, None),
        (INF, d19, None),
        (18.3735, 5.94, 1.51533),  # 20
        (-516.7792, 0.28, None),
        (38.9054, 1.45, 1.741),
        (15.3846, 9.44, 1.48749),
        (-23.3077, 0.2, None),
        (-278.1573, 1.15, 1.8061),  # 25
        (17.639, 7.0, 1.48749),
        (-34.6815, d27, None),
        (INF, 0.7, 1.51633),
        (INF, 0.4, None),
        (INF, 0.5, 1.542),  # 30
        (INF, 2.8, 1.54771),
        (INF, 0.5, None),
        (INF, 0.762, 1.5231),
        (INF, 1.3189, None),  # 34
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7009780B2/lens-table-3")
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
