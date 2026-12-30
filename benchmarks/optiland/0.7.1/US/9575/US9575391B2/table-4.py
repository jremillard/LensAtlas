"""Zoom lens, 23 elements, 24.3 to 294.99 mm, f/4.1 to 5.89. Optiland 0.7.1.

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

POSITIONS = {  # d5, d16, d17, d28, d33, d42
    1: (2.3, 20.61, 26.33, 0.81, 13.83, 38.89),
    2: (31.28, 3.14, 7.05, 11.39, 3.24, 91.12),
    3: (90.82, 0.5, 1.0, 13.64, 1.0, 96.32),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 1.79515e-05, -4.32442e-08, 8.79878e-11, -7.98746e-14),
    7: (0.0, 6.54163e-06, 4.63763e-09, -6.77907e-11, 8.00478e-13),
    8: (0.0, -3.12178e-06, 2.99486e-09, 8.37239e-11, -1.35083e-13),
    28: (0.0, 7.04783e-06, -9.97816e-09, 1.78001e-11, -4.22406e-14),
    33: (0.0, -4.31898e-06, 1.01275e-08, -6.15621e-11, 1.15671e-13),
}  # fmt: skip


def rows(d5, d16, d17, d28, d33, d42):
    """Surfaces 1 to 42: radius, thickness, index."""
    return [
        (227.782, 2.0, 1.883),  # 1
        (80.81, 8.74, 1.497),
        (-754.473, 0.15, None),
        (82.226, 6.67, 1.59522),
        (1213.652, d5, None),  # 5
        (-1923.842, 1.6, 1.854),
        (20.809, 7.07, None),
        (-51.953, 1.3, 1.854),
        (33.332, 3.7, 1.85478),
        (460.674, 0.15, None),  # 10
        (1832.726, 3.45, 1.72047),
        (-38.45, 1.54, None),
        (-22.981, 1.2, 1.59522),
        (-125.245, 0.15, None),
        (150.623, 2.8, 1.8),  # 15
        (-143.898, d16, None),
        (INF, d17, None),
        (INF, 0.0, None),
        (74.96, 3.38, 1.63854),
        (-1029.641, 0.15, None),  # 20
        (56.773, 3.46, 1.59522),
        (256.437, 0.15, None),
        (40.411, 5.98, 1.51742),
        (-160.442, 1.5, 2.001),
        (635.862, 0.15, None),  # 25
        (36.464, 1.5, 2.001),
        (19.249, 8.55, 1.58313),
        (-110.217, d28, None),
        (-1128.192, 1.1, 1.883),
        (98.181, 0.95, None),  # 30
        (-127.544, 1.1, 1.883),
        (22.32, 3.36, 1.84666),
        (91.124, d33, None),
        (47.777, 5.76, 1.497),
        (-52.463, 0.15, None),  # 35
        (96.08, 1.3, 2.001),
        (21.618, 4.41, 1.497),
        (37.474, 1.47, None),
        (38.163, 6.93, 1.69895),
        (-62.571, 1.84, None),  # 40
        (-30.876, 1.5, 1.883),
        (-56.114, d42, None),  # 42
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9575391B2/table-4")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
