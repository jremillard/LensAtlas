"""Zoom lens, 7 elements, 7.87 to 22.67 mm, f/1.86 to 2.93. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.39  # no value depends on it

POSITIONS = {  # d3, d9, d11, d13
    1: (19.5, 5.74, 2.05, 0.48),
    2: (8.63, 6.07, 4.8, 0.41),
    3: (1.9, 14.93, 8.03, 0.29),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 1.90374e-06, -3.84263e-07, 8.63693e-09, 6.67354e-12, -1.53332e-12, 1.13376e-14),
    3: (0.0, -2.63248e-05, 2.90936e-07, -1.20811e-08, 1.8537e-10, 0.0, 0.0),
    5: (-0.263, -5.86359e-05, 2.39004e-07, 2.34845e-08, 5.34915e-10, 0.0, 0.0),
    6: (-234.189, 2.88968e-05, 1.01712e-06, 9.63087e-09, 7.6455e-10, 0.0, 0.0),
    10: (-6.835, 1.00639e-06, -4.88584e-06, 0.0, 0.0, 0.0, 0.0),
    11: (0.0, -0.000499152, -9.09044e-07, 0.0, 0.0, 0.0, 0.0),
    12: (0.0, -0.00155873, 5.84821e-06, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d9, d11, d13):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (-45.206, 0.9, 1.6935),  # 1
        (11.291, 1.8, 1.84666),
        (17.553, d3, None),
        (INF, 0.1, None),
        (9.783, 2.26, 1.7432),  # 5
        (-107.62, 0.1, None),
        (6.333, 2.0, 1.72916),
        (9.228, 0.6, 2.0017),
        (4.744, d9, None),
        (14.018, 2.72, 1.6935),  # 10
        (260.132, d11, None),
        (130.344, 1.0, 1.52542),
        (INF, d13, None),
        (INF, 0.74, 1.54771),
        (INF, 0.5, None),  # 15
        (INF, 0.5, 1.51633),
        (INF, 0.9, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7474472B2/example-10")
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
