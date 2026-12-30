"""Zoom lens, 12 elements, 4.55 to 104.57 mm, f/3.1 to 7.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.23  # no value depends on it

POSITIONS = {  # d6, d12, d19, d21, d23
    1: (0.32, 16.82, 3.54, 2.37, 5.25),
    2: (13.23, 5.07, 10.45, 7.05, 3.06),
    3: (26.71, 0.54, 9.65, 15.19, 1.04),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, 1.2863e-05, 1.4461e-05, -2.6736e-06, 7.3167e-08),
    10: (0.0, -7.6007e-05, 1.2804e-05, -2.052e-06, 6.3399e-08),
    14: (0.0, -0.00026473, 1.3257e-05, -1.5481e-06, 4.7987e-08),
    15: (0.0, 0.00030059, 1.5872e-05, -2.0781e-06, 7.2991e-08),
    22: (0.0, 3.5939e-05, -3.2962e-05, 1.4721e-06, -2.9151e-08),
    23: (0.0, 0.000299, -4.04e-05, 1.63e-06, -2.87e-08),
}  # fmt: skip


def rows(d6, d12, d19, d21, d23):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (45.63, 1.0, 1.91082),  # 1
        (25.376, 0.1, None),
        (26.504, 3.35, 1.497),
        (-202.144, 0.15, None),
        (20.762, 2.72, 1.497),  # 5
        (103.805, d6, None),
        (67.214, 0.4, 1.883),
        (5.625, 3.0, None),
        (-9.891, 0.45, 1.74156),
        (31.018, 0.36, None),  # 10
        (20.004, 1.45, 1.94595),
        (-48.069, d12, None),
        (INF, 0.66, None),
        (7.119, 2.7, 1.58313),
        (-57.504, 0.94, None),  # 15
        (22.237, 0.84, 1.90366),
        (5.353, 0.01, 1.56384),
        (5.353, 2.4, 1.51633),
        (-10.877, d19, None),
        (-31.402, 0.4, 1.51633),  # 20
        (9.037, d21, None),
        (19.309, 2.5, 1.4971),
        (-12.531, d23, None),
        (INF, 0.3, 1.51633),
        (INF, 0.4, None),  # 25
        (INF, 0.5, 1.51633),
        (INF, 0.53, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8755125B2/example-1")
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
