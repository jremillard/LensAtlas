"""Zoom lens, 7 elements, 8.17 to 23.49 mm, f/1.86 to 3.35. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.41  # no value depends on it

POSITIONS = {  # d3, d9, d11, d13
    1: (18.23, 5.72, 1.47, 1.2),
    2: (9.18, 9.27, 2.41, 0.54),
    3: (2.05, 19.64, 2.19, 0.3),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 4.98101e-05, 2.62991e-07, -1.54568e-08, 5.46523e-10, -8.17649e-12, 3.64148e-14),
    3: (0.0, -1.34508e-05, 8.32834e-08, 2.05078e-08, -3.59245e-10, 0.0, 0.0),
    5: (-2.484, -4.56019e-05, 1.56225e-07, -5.92118e-08, -5.94787e-11, 0.0, 0.0),
    6: (-1.006, -7.09011e-07, -5.19547e-07, -3.21483e-08, -3.47781e-10, 0.0, 0.0),
    11: (-3.068, -0.000115031, -1.41621e-06, 2.96767e-08, 0.0, 0.0, 0.0),
    12: (0.0, -0.00117795, 1.48055e-05, -1.8196e-08, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d9, d11, d13):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (-20.204, 0.9, 1.497),  # 1
        (17.545, 1.8, 1.84666),
        (23.794, d3, None),
        (INF, 0.1, None),
        (18.034, 2.2, 1.6935),  # 5
        (-27.012, 0.1, None),
        (6.333, 2.6, 1.883),
        (12.298, 0.6, 1.92286),
        (4.561, d9, None),
        (53.796, 2.8, 1.7432),  # 10
        (-14.0, d11, None),
        (-24.948, 1.0, 1.52542),
        (-14.904, d13, None),
        (INF, 0.74, 1.54771),
        (INF, 0.5, None),  # 15
        (INF, 0.5, 1.51633),
        (INF, 0.63, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7474472B2/example-8")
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
