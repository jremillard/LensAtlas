"""Zoom lens, 9 elements, 4.71 to 17.2 mm, f/3 to 5.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.24  # no value depends on it

POSITIONS = {  # d10, d16, d22
    1: (22.19, 1.34, 1.121506),
    2: (4.1, 7.37, 1.105111),
    3: (0.8, 11.39, 1.082308),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (-2.04787, 0.000893475, 9.83531e-06, 1.0924e-06, 1.30132e-07),
    13: (-24.3093, 0.000471249, 2.02216e-05, 9.59498e-07, 2.13765e-07),
    19: (-524460.0, -0.00159761, -5.35728e-06, 2.83552e-06, 8.20922e-08),
    20: (-3.79995, -0.00132477, -1.50934e-05, 2.37139e-06, 7.29888e-08),
}  # fmt: skip


def rows(d10, d16, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (24.836, 4.8, 1.48749),  # 1
        (624.17, 0.15, None),
        (52.758, 1.0, 1.883),
        (9.454, 3.99, None),
        (INF, 10.0, 1.7725),  # 5
        (INF, 0.62, None),
        (-116.585, 0.6, 1.883),
        (11.497, 0.39, None),
        (11.586, 2.2, 1.84666),
        (96.006, d10, None),  # 10
        (INF, 0.8, None),
        (6.26, 2.0, 1.6935),
        (-29.247, 0.4, None),
        (6.846, 1.6, 1.6935),
        (38.913, 0.5, 1.80518),  # 15
        (3.683, d16, None),
        (-19.887, 0.8, 1.5927),
        (253.579, 5.01, None),
        (-144.382, 2.0, 1.73077),
        (-8.877, 1.5, None),  # 20
        (INF, 1.25, 1.51633),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7619832B2/example-3")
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
