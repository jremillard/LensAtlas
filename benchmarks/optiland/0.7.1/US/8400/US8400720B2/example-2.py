"""Projection zoom lens, 15 elements, 34 to 57.98 mm, f/1.97 to 2.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d11, d14, d17, d25, d31
    1: (33.92, 25.88, 5.9, 1.5, 1.02, 7.047237),
    2: (13.86, 18.76, 9.51, 6.98, 19.25, 6.757644),
    3: (3.62, 5.6, 9.85, 18.49, 30.59, 6.380818),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, -4.535e-06, 4.84e-09, -4.557e-13, -4.466e-14, 1.632e-17),
    4: (0.0, -1.084e-05, -1.282e-09, 1.422e-12, -8.458e-14, 5.324e-17),
}  # fmt: skip


def rows(d9, d11, d14, d17, d25, d31):
    """Surfaces 1 to 31: radius, thickness, index."""
    return [
        (32.54, 6.39, 1.8118),  # 1
        (22.05, 9.4, None),
        (116.41, 2.5, 1.5852),
        (37.13, 8.51, None),
        (-38.69, 1.8, 1.489),  # 5
        (313.77, 3.21, 1.8118),
        (-117.02, 2.85, None),
        (-177.81, 2.95, 1.732),
        (-69.71, d9, None),
        (57.53, 4.29, 1.732),  # 10
        (463.14, d11, None),
        (57.09, 2.96, 1.8118),
        (204.17, 5.0, None),
        (INF, d14, None),
        (-256.48, 1.5, 1.7038),  # 15
        (28.62, 5.44, 1.5181),
        (-101.39, d17, None),
        (36.89, 4.21, 1.5181),
        (-62.85, 2.3, 1.6771),
        (30.19, 6.54, None),  # 20
        (-20.77, 1.35, 1.7249),
        (90.07, 8.56, 1.489),
        (-27.08, 1.0, None),
        (144.18, 7.99, 1.4983),
        (-38.45, d25, None),  # 25
        (82.04, 4.55, 1.8155),
        (-306.37, 1.51, None),
        (INF, 31.74, 1.5181),
        (INF, 7.5, 1.5181),
        (INF, 19.5, 1.8119),  # 30
        (INF, d31, None),  # 31
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8400720B2/example-2")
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
