"""Folded zoom lens for flat cameras, 5.07 to 17.4 mm, example 5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.25  # no value depends on it

POSITIONS = {  # d6, d11, d14, d17
    1: (0.6, 10.6, 6.08, 1.51),
    2: (6.62, 4.58, 4.22, 3.37),
    3: (10.7, 0.5, 2.05, 5.54),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -0.000280087, 2.57808e-07, -6.141e-09, 0.0),
    5: (0.0, -9.94851e-05, -1.07743e-06, 6.82436e-09, -7.48279e-12),
    6: (0.0, 0.000176563, -1.61036e-06, 2.96282e-08, -5.43384e-11),
    12: (0.0, 0.00019078, 1.24591e-05, 1.38666e-06, 3.36379e-08),
    13: (0.0, 0.000539898, 7.51223e-06, 3.65925e-06, -5.29379e-08),
    15: (0.0, -0.000416938, 3.24274e-05, -4.85028e-06, 2.36668e-07),
}  # fmt: skip


def rows(d6, d11, d14, d17):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (-215.357, 0.8, 2.0017),  # 1
        (11.627, 1.81, None),
        (INF, 8.4, 1.816),
        (INF, 0.3, None),
        (9.196, 2.58, 1.80139),  # 5
        (2066.991, d6, None),
        (-101.388, 0.5, 1.883),
        (10.175, 1.11, None),
        (-102.211, 1.3, 1.92286),
        (-7.495, 0.46, 1.883),  # 10
        (19.286, d11, None),
        (7.438, 1.55, 1.6779),
        (48.124, 1.0, None),
        (INF, d14, None),
        (8.066, 3.27, 1.62299),  # 15
        (-6.213, 0.54, 1.92286),
        (-12.576, d17, None),
        (-12.055, 0.5, 2.0033),
        (6.159, 3.27, 1.51633),
        (-12.008, 0.96, None),  # 20
        (11.752, 1.8, 1.84666),
        (13.545, 2.44, None),
        (INF, 0.5, 1.5168),
        (INF, 0.5, None),
        (INF, 0.5, 1.5168),  # 25
        (INF, 0.37, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7643223B2/example-5")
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
