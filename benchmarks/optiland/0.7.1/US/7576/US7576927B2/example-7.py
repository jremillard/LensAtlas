"""Zoom lens, 8 elements, 6.62 to 32.03 mm, f/3.92 to 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.33  # no value depends on it

POSITIONS = {  # d2, d6, d13, d15
    1: (0.71, 15.87, 3.88, 4.09),
    2: (5.73, 8.1, 8.34, 5.74),
    3: (11.73, 1.77, 13.07, 8.38),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.694, 6.14212e-06, 2.651e-07, 9.42196e-09, -3.84274e-12),
    2: (-24.719, -3.26002e-05, 1.23035e-06, -1.54692e-09, 1.34047e-11),
    3: (-24.002, 0.000228397, -4.71199e-06, 1.06101e-08, 4.53768e-10),
    4: (-0.448, 0.000698069, 2.90492e-06, -2.7084e-08, -7.27663e-09),
    8: (-0.263, -0.000168267, 4.60773e-05, -1.56338e-06, 4.67614e-07),
    9: (29.398, 0.000545975, 3.91554e-05, 5.61313e-07, 3.74597e-07),
}  # fmt: skip


def rows(d2, d6, d13, d15):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (25.228, 3.13, 1.497),  # 1
        (-39.416, d2, None),
        (-17.053, 0.79, 1.8061),
        (6.915, 1.62, None),
        (8.938, 1.62, 1.92286),  # 5
        (14.637, d6, None),
        (INF, -0.2, None),
        (5.928, 1.42, 1.7432),
        (-32.457, 0.46, None),
        (8.74, 1.89, 1.56883),  # 10
        (-26.44, 0.01, 1.56384),
        (-26.44, 0.56, 1.80518),
        (3.865, d13, None),
        (14.479, 2.31, 1.65412),
        (-39.388, d15, None),  # 15
        (INF, 0.81, 1.54771),
        (INF, 0.57, None),
        (INF, 0.47, 1.51633),
        (INF, 0.6, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7576927B2/example-7")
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
