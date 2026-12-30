"""Zoom lens, 6 elements, 36 to 78 mm, f/4.1 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8, d9, d13
    1: (4.0, 4.443, 7.0, 43.01368),
    2: (19.873, 4.385, 4.0, 46.07036),
    3: (36.7, 3.0, 1.0, 50.45297),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, 1.5802e-06, 0.0, 0.0, 0.0, 0.0),
    3: (0.0, 1.6485e-06, 0.0, 0.0, 0.0, 0.0),
    4: (0.0, -6.4444e-07, 0.0, 0.0, 0.0, 0.0),
    5: (0.0, -2.6967e-07, 0.0, 0.0, 0.0, 0.0),
    7: (0.0, 1.0238e-05, 6.9817e-08, -4.3795e-11, -5.9622e-13, 8.8122e-16),
    8: (0.0, -1.3214e-05, -5.0811e-08, -7.5223e-11, -1.0203e-12, -1.9776e-14),
    10: (0.0, -3.1185e-05, -1.1489e-07, -9.4553e-10, -1.2912e-11, -1.0962e-13),
    11: (0.0, 3.2059e-05, 5.9924e-08, -1.5392e-09, -3.0909e-11, -2.7685e-13),
    12: (0.0, -4.5835e-05, -2.0291e-07, -5.2258e-09, -1.503e-11, 7.2496e-14),
    13: (0.0, 1.7395e-06, 2.1583e-08, 5.3292e-10, 3.221e-12, 1.3377e-14),
}  # fmt: skip


def rows(d4, d8, d9, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (41.484, 1.7, 1.84666),  # 1
        (31.457, 3.0, None),
        (34.612, 9.0, 1.671),
        (142.34, d4, None),
        (-1099.892, 2.5, 1.7725),  # 5
        (11.077, 3.939, None),
        (17.438, 3.0, 1.78472),
        (27.707, d8, None),
        (INF, d9, None),
        (13.622, 8.0, 1.5168),  # 10
        (-21.377, 1.0, None),
        (38.698, 2.868, 1.84666),
        (17.961, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5257135A/embodiment-12")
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
