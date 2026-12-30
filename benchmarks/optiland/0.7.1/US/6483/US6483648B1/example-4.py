"""Zoom lens, 12 elements, 14.36 to 140.5 mm, f/3.66 to 4.42. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.72  # no value depends on it

POSITIONS = {  # d5, d12, d15, d17, d22
    1: (1.2, 23.4, 1.673, 22.806, 33.714294),
    2: (21.143, 8.33, 11.054, 15.264, 45.950371),
    3: (33.231, 1.122, 38.777, 1.9, 44.78691),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 2.0699e-05, -4.1251e-09, 1.1112e-10, 0.0),
    8: (0.0, -2.8114e-05, -1.2893e-07, -2.8298e-10, 9.1108e-12),
    14: (0.0, -2.5544e-05, -5.1169e-08, 4.6979e-10, -4.1023e-12),
    21: (0.0, 1.2216e-05, -2.1992e-09, 1.2702e-10, 1.8308e-14),
    22: (0.0, 2.4188e-05, -4.612e-09, 1.4094e-10, 0.0),
}  # fmt: skip


def rows(d5, d12, d15, d17, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (89.152, 1.5, 1.84666),  # 1
        (45.882, 8.6, 1.60311),
        (-419.179, 0.1, None),
        (38.411, 5.0, 1.497),
        (158.939, d5, None),  # 5
        (-2307.27, 0.85, 1.7725),
        (17.969, 5.912, None),
        (-27.885, 0.8, 1.762),
        (26.513, 0.222, None),
        (28.519, 5.678, 1.84666),  # 10
        (-14.662, 0.85, 1.801),
        (78.835, d12, None),
        (INF, 0.85, None),
        (20.371, 3.75, 1.48749),
        (-31.03, d15, None),  # 15
        (-50.5, 0.85, 1.7859),
        (181.728, d17, None),
        (38.678, 6.128, 1.497),
        (-26.037, 0.7, 1.80518),
        (-66.745, 0.145, None),  # 20
        (41.819, 4.045, 1.60311),
        (-457.095, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6483648B1/example-4")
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
