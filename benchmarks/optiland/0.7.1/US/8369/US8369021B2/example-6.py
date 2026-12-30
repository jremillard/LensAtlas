"""Zoom lens, 8 elements, 10.57 to 30 mm, f/2.76 to 5.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.53  # no value depends on it

POSITIONS = {  # d5, d14, d15, d17
    1: (26.84096, 1.07045, 15.81175, 4.999945),
    2: (10.55391, 6.16931, 19.98355, 4.999897),
    3: (1.28586, 14.40435, 26.7213, 4.999819),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    3: (-0.9625, 2.2189e-05, 1.4059e-05, 0.0, -2.767e-07, 0.0, 1.8788e-09, 0.0, -2.5691e-11),
}  # fmt: skip


def rows(d5, d14, d15, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (93.4396, 1.2, 1.7725),  # 1
        (10.1878, 0.12, 1.55389),
        (7.7047, 8.3448, None),
        (21.4779, 2.6543, 1.86074),
        (38.8092, d5, None),  # 5
        (32.3261, 2.0, 1.497),
        (-43.4769, 0.0618, None),
        (INF, 0.5, None),
        (14.5431, 3.0, 1.5168),
        (-24.4746, 1.0, 1.7725),  # 10
        (42.2708, 6.8153, None),
        (32.1776, 1.0, 1.834),
        (9.1722, 3.0, 1.5168),
        (-22.8219, d14, None),
        (INF, d15, None),  # 15
        (INF, 3.0, 1.5168),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8369021B2/example-6")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
