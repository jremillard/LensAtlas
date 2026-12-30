"""Zoom lens, 8 elements, 7.32 to 20.95 mm, f/1.86 to 3.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.37  # no value depends on it

POSITIONS = {  # d3, d9, d13, d15
    1: (19.41, 2.74, 1.12, 2.42),
    2: (10.28, 5.59, 4.3, 1.2),
    3: (5.74, 14.38, 5.22, 0.54),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.69, 0.000100171, -1.63342e-07, 0.0, 2.47553e-12),
    3: (-2.051, 8.63337e-05, -3.14892e-08, 7.47008e-09, 0.0),
    4: (-0.478, -0.000121096, 2.15656e-06, -1.23897e-07, 1.80977e-09),
    5: (-8.737, -3.31436e-05, -1.24138e-06, -6.21293e-09, 5.65326e-10),
    6: (0.224, -2.71845e-05, -6.16672e-06, 1.14404e-07, -6.55772e-09),
    12: (-511.997, -0.00013564, -9.45635e-06, -1.55393e-07, 0.0),
    13: (0.91, -0.00017159, -7.55572e-06, -1.11729e-08, -1.29134e-09),
    14: (-0.773, -0.00136202, 7.62379e-05, 0.0, 0.0),
    15: (0.0, 0.0, 7.95903e-05, 1.49209e-07, 0.0),
}  # fmt: skip


def rows(d3, d9, d13, d15):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (-18.164, 0.9, 1.51633),  # 1
        (13.285, 1.8, 1.83918),
        (17.066, d3, None),
        (13.962, 2.2, 1.7432),
        (-25.345, 0.1, None),  # 5
        (6.022, 2.89, 1.8061),
        (119.085, 0.5, 2.00069),
        (4.353, 1.72, None),
        (INF, d9, None),
        (-8.9, 0.8, 1.92286),  # 10
        (-12.685, 0.18, None),
        (64.569, 2.55, 1.8061),
        (-13.461, d13, None),
        (-11.384, 1.0, 1.52542),
        (-6.418, d15, None),  # 15
        (INF, 0.74, 1.54771),
        (INF, 0.5, None),
        (INF, 0.5, 1.51633),
        (INF, 0.55, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7382547B2/example-1")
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
