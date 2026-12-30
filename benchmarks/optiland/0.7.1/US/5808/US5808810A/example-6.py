"""Zoom lens, 6 elements, 5.15 to 14.935 mm, f/2.87 to 4.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.26  # no value depends on it

POSITIONS = {  # d2, d6, d7, d13, d18
    1: (2.4, 7.69, 8.132, 1.2, 4.27574),
    2: (7.627, 2.463, 5.775, 3.557, 4.275785),
    3: (8.89, 1.2, 1.2, 8.132, 4.274672),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (0.0, 3.518e-05, 4.8223e-05, -2.4581e-06, -8.5903e-08, -2.7065e-09),
    6: (0.0, -0.00083375, 2.4997e-05, -5.3112e-06, -1.652e-08, -4.5693e-09),
    8: (0.0, -0.00044694, 2.0103e-06, -1.2654e-06, 7.0664e-08, -1.6197e-09),
    12: (0.0, -0.00024111, -2.2362e-05, 2.4e-06, -1.4152e-07, 2.4852e-09),
}  # fmt: skip


def rows(d2, d6, d7, d13, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (22.9641, 2.4, 1.48749),  # 1
        (130.1172, d2, None),
        (-429.8425, 0.8, 1.60311),
        (3.7788, 1.9, None),
        (63.8413, 2.0, 1.80518),  # 5
        (-40.8753, d6, None),
        (INF, d7, None),
        (6.1854, 3.9, 1.58913),
        (-74.9799, 0.15, None),
        (22.5208, 0.8, 1.84666),  # 10
        (6.7746, 1.0, None),
        (15.5782, 2.3, 1.713),
        (-15.421, d13, None),
        (INF, 3.2222, 1.51633),
        (INF, 1.7778, 1.617),  # 15
        (INF, 1.1111, None),
        (INF, 0.8333, 1.51633),
        (INF, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5808810A/example-6")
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
