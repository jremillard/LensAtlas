"""Zoom lens, 4 elements, 4.38 to 16.9 mm, f/2.84 to 5.07. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.22  # no value depends on it

POSITIONS = {  # d4, d9
    1: (25.2, 7.72),
    2: (9.37, 11.24),
    3: (1.0, 18.43),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.00093341, -1.30751e-05, 6.70483e-08),
    2: (0.0, -0.000618417, 4.1018e-05, -7.84432e-07),
    3: (0.0, -0.00101784, 4.66075e-06, 1.15224e-07),
    4: (0.0, -0.000378733, -7.08997e-06, 1.63277e-07),
    6: (0.0, -0.00080453, -3.34025e-05, -6.46621e-06),
    7: (0.0, 0.00252254, -0.000458004, 3.15723e-05),
    8: (0.0, 0.00740135, -0.000303505, 1.41481e-05),
    9: (0.0, 0.00867706, 0.000194947, 2.90374e-05),
}  # fmt: skip


def rows(d4, d9):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (-21.847, 1.2, 1.883),  # 1
        (6.937, 2.47, None),
        (9.213, 2.21, 1.84666),
        (32.046, d4, None),
        (INF, 0.8, None),  # 5
        (3.998, 3.54, 1.497),
        (-21.908, 0.0, None),
        (-33.149, 0.8, 1.84666),
        (17.323, d9, None),
        (INF, 1.44, 1.54771),  # 10
        (INF, 0.8, None),
        (INF, 0.8, 1.51633),
        (INF, 1.0, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7212242B2/example-11")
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
