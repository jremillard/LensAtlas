"""Zoom lens for a 35 mm camera, 8 elements, 36.23 to 68 mm, f/3.6 to 4.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d16
    1: (30.0, 38.51),
    2: (11.8, 47.31),
    3: (1.0, 57.12),
}

ASPHERES = {  # surface: K, A4, A5, A6, A7, A8, A9, A10, A11, A12
    15: (5.291, -1.3606e-05, -1.3228e-06, -1.78923e-07, -2.0266e-08, -1.4326e-09, 3.1369e-13, 1.67136e-11, 0.0, 2.60131e-14),
    16: (32.2787, 7.5463e-06, -1.6524e-06, -2.7755e-07, -2.5254e-08, -1.6251e-09, -8.8997e-11, -1.0505e-11, 0.0, -6.9858e-13),
}  # fmt: skip


def rows(d6, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (172.701, 1.5, 1.72342),  # 1
        (28.754, 2.7, None),
        (61.376, 1.4, 1.8061),
        (30.165, 4.0, None),
        (31.493, 3.5, 1.80518),  # 5
        (84.76, d6, None),
        (18.19, 4.3, 1.58913),
        (275.556, 2.4, None),
        (15.885, 3.0, 1.58913),
        (25.604, 1.3, None),  # 10
        (374.624, 2.5, 1.80518),
        (14.424, 2.8, None),
        (17.86, 2.7, 1.62588),
        (-113.902, 0.4, None),
        (-273.101, 1.0, 1.67003),  # 15
        (47.839, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4726666A/embodiment-4")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, 0.0, *terms],  # starts with r^1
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
