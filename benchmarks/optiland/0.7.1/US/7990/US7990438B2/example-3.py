"""Zoom lens, 8 elements, 6.53 to 31.35 mm, f/1.84 to 2.54. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.33  # no value depends on it

POSITIONS = {  # d4, d8, d14, d16
    1: (0.95, 18.14, 3.4, 3.86),
    2: (6.21, 7.29, 4.17, 5.8),
    3: (11.54, 1.35, 10.53, 2.98),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.413, -1.62992e-05, -1.56441e-07, 2.1101e-09, -8.78346e-12),
    4: (-9.142, -5.96973e-07, -4.80555e-08, 1.47942e-09, -6.75206e-12),
    5: (-0.72, 2.01103e-05, 3.69048e-06, -5.35288e-08, 2.68214e-10),
    6: (-0.713, -0.000286652, 3.67021e-06, 6.89531e-08, -1.37487e-09),
    10: (0.199, -0.000213259, -3.81513e-06, 2.31037e-09, -1.84701e-09),
    11: (0.0, 2.99129e-05, 1.41415e-05, -6.42403e-07, 1.38786e-08),
    12: (0.0, -0.00024061, 3.55181e-06, -2.99979e-07, -1.20631e-08),
    15: (0.0, -3.62021e-05, 4.44206e-06, -7.43421e-08, 2.82397e-10),
}  # fmt: skip


def rows(d4, d8, d14, d16):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (325.405, 1.0, 2.00069),  # 1
        (27.199, 0.1, None),
        (15.067, 4.27, 1.77377),
        (-38.403, d4, None),
        (-16.42, 0.8, 1.8061),  # 5
        (7.005, 3.04, None),
        (20.739, 1.78, 1.94595),
        (160.814, d8, None),
        (INF, 0.1, None),
        (6.981, 3.81, 1.58913),  # 10
        (-36.565, 0.1, None),
        (7.062, 2.72, 1.8061),
        (-57.657, 0.52, 2.00069),
        (4.263, d14, None),
        (11.54, 2.3, 1.7433),  # 15
        (62.647, d16, None),
        (INF, 0.5, 1.54771),
        (INF, 0.6, None),
        (INF, 0.6, 1.51633),
        (INF, 0.36, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7990438B2/example-3")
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
