"""Zoom projection lens, 15 elements, 21.8 to 31.96 mm, f/1.85 to 2.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d9, d11, d17, d25, d31
    1: (3.47, 31.81, 25.25, 1.89, 0.7, 4.889864),
    2: (3.47, 20.09, 23.25, 7.74, 8.58, 4.881578),
    3: (3.47, 7.36, 14.24, 22.18, 15.86, 4.905726),
    4: (4.26, 31.02, 25.25, 1.89, 0.7, 4.892204),
    5: (2.64, 32.64, 25.25, 1.89, 0.7, 4.888585),
    6: (4.26, 6.57, 14.24, 22.18, 15.86, 4.910745),
    7: (2.64, 8.19, 14.24, 22.18, 15.86, 4.902984),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 2.994e-05, -8.53e-08, 2.529e-10, -3.394e-13, 1.099e-16),
    4: (0.0, 2.05e-05, -9.984e-08, 1.809e-10, -1.919e-14, -8.454e-16),
}  # fmt: skip


def rows(d7, d9, d11, d17, d25, d31):
    """Surfaces 1 to 31: radius, thickness, index."""
    return [
        (39.964, 2.0, 1.805),  # 1
        (20.625, 6.39, None),
        (70.343, 3.2, 1.529),
        (27.417, 12.33, None),
        (-24.762, 1.7, 1.487),  # 5
        (268.348, 5.58, 1.8),
        (-48.704, d7, None),
        (-49.535, 3.09, 1.834),
        (-41.449, d9, None),
        (51.526, 5.09, 1.834),  # 10
        (-1038.197, d11, None),
        (101.164, 4.92, 1.487),
        (-29.19, 1.2, 1.806),
        (-591.118, 2.05, None),
        (-49.409, 2.8, 1.805),  # 15
        (-33.951, 0.5, None),
        (INF, d17, None),
        (-81.2, 1.2, 1.8),
        (22.137, 7.21, 1.589),
        (-35.93, 1.93, None),  # 20
        (-22.287, 1.3, 1.8),
        (69.202, 6.18, 1.487),
        (-37.236, 0.61, None),
        (137.58, 8.77, 1.496),
        (-30.718, d25, None),  # 25
        (88.953, 3.85, 1.805),
        (-229.28, 1.3, None),
        (INF, 34.6, 1.516),
        (INF, 4.0, None),
        (INF, 21.0, 1.805),  # 30
        (INF, d31, None),  # 31
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7817345B2/example-2")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
