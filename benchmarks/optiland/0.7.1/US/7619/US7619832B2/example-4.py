"""Zoom lens, 8 elements, 4.7 to 17.48 mm, f/2.9 to 5.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.24  # no value depends on it

POSITIONS = {  # d8, d14, d20
    1: (21.69, 1.69, 1.098627),
    2: (3.96, 8.37, 1.094611),
    3: (0.79, 12.82, 1.084103),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (-2.13082, 0.000970421, 1.88054e-05, 7.25651e-07, 1.47315e-07),
    11: (0.687585, 0.000562449, 2.90541e-05, 1.23619e-06, 2.14543e-07),
    17: (-524460.0, -0.00134953, 7.75565e-06, 2.40415e-06, 6.8285e-08),
    18: (-3.8627, -0.0011549, -1.03846e-05, 2.39892e-06, 6.30842e-08),
}  # fmt: skip


def rows(d8, d14, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (26.182, 1.2, 1.883),  # 1
        (12.548, 4.06, None),
        (INF, 15.0, 1.7725),
        (INF, 0.46, None),
        (481.879, 0.6, 1.883),  # 5
        (10.074, 0.85, None),
        (10.76, 2.2, 1.84666),
        (32.602, d8, None),
        (INF, 0.8, None),
        (6.238, 2.0, 1.6935),  # 10
        (-43.029, 0.48, None),
        (6.306, 1.6, 1.6935),
        (24.26, 0.5, 1.80518),
        (3.536, d14, None),
        (-94.68, 0.8, 1.5927),  # 15
        (22.419, 4.6, None),
        (-219.255, 2.0, 1.73077),
        (-8.195, 1.5, None),
        (INF, 1.25, 1.51633),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7619832B2/example-4")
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
