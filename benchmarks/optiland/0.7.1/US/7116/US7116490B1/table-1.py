"""Zoom lens, 7 elements, 7.53 to 21.6 mm, f/3.65 to 6.81. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.38  # no value depends on it

POSITIONS = {  # d6, d14, d18
    1: (12.3, 0.5, 0.4410836),
    2: (5.23, 4.36, 0.3122797),
    3: (1.3, 10.49, 0.1236439),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    8: (0.0, 0.000518684, 0.000152252, -2.55142e-05, 7.69051e-06, -1.34692e-06, 1.59174e-07, -7.72594e-09),
    9: (0.0, 0.00104124, 0.000305539, -8.93235e-05, 2.73637e-05, -4.77924e-06, 5.00281e-07, -2.15897e-08),
    13: (0.0, -0.00876392, 0.000688844, -0.000108332, 5.51689e-06, 0.0, 0.0, 0.0),
    14: (0.0, -0.00739172, 0.000809028, -0.000126342, 1.29557e-05, -8.77444e-07, 3.69356e-08, -6.616e-10),
}  # fmt: skip


def rows(d6, d14, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (16.477, 1.0, 1.72824),  # 1
        (5.352, 2.15, None),
        (-23.302, 1.0, 1.6453),
        (13.484, 0.11, None),
        (9.531, 2.17, 1.80517),  # 5
        (INF, d6, None),
        (INF, 0.3, None),
        (6.140784, 1.92, 1.49175),
        (-23.083711, 0.1, None),
        (21.0, 1.9, 1.50679),  # 10
        (-7.579, 3.01, 1.80517),
        (-74.662, 8.51, None),
        (-9.698561, 1.0, 1.58546),
        (-29.97097, d14, None),
        (INF, 0.5, 1.51679),  # 15
        (INF, 0.5, None),
        (INF, 0.6, 1.51632),
        (INF, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7116490B1/table-1")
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
