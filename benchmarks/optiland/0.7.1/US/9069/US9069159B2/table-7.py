"""Zoom lens, 7 elements, 4.43 to 21.04 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.22  # no value depends on it

POSITIONS = {  # d6, d13, d15
    1: (11.9509, 3.7601, 1.2137),
    2: (3.4759, 6.3573, 3.5726),
    3: (0.7, 18.5324, 2.1267),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (0.148707249, 0.000532394, 2.68517e-05, -1.1304e-07, 1.69928e-08, 3.88981e-09, 0.0, 0.0),
    5: (0.000656538, 0.001091214, -9.82418e-05, 2.8988e-05, -4.30558e-06, 3.51605e-07, -1.4377e-08, 2.40421e-10),
    8: (0.002680175, -0.000569554, 0.000289697, -8.76799e-05, 2.74724e-05, -3.74389e-06, 2.95377e-07, -6.58311e-10),
    9: (0.0, 0.000756394, 2.23497e-05, 0.000133687, -5.77752e-05, 1.31005e-05, -8.91004e-07, 0.0),
    13: (0.0, 0.002777755, 0.000462935, -0.000195141, 5.3647e-05, 4.73992e-06, -3.88954e-06, 0.0),
    14: (0.0, 0.000250829, -2.00042e-05, -6.04321e-07, 2.50371e-08, 0.0, 0.0, 0.0),
    15: (0.0, -0.000630892, -1.30592e-05, -2.03079e-07, 5.19281e-09, 5.79898e-10, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d13, d15):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (260.0, 0.6, 1.87),  # 1
        (6.731, 1.9, None),
        (52.917, 1.65, 1.74),
        (-9.495, 0.1, None),
        (-7.715, 0.6, 1.6),  # 5
        (-416.65, d6, None),
        (INF, 0.1, None),
        (4.896, 1.346, 1.6),
        (-62.185, 0.1, None),
        (7.956, 1.69, 1.89),  # 10
        (-91.733, 0.1, None),
        (678.344, 1.579, 1.83),
        (3.579, d13, None),
        (60.0, 1.6, 1.6),
        (-15.854, d15, None),  # 15
        (INF, 0.72, 1.51633),
        (INF, 0.59, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9069159B2/table-7")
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
