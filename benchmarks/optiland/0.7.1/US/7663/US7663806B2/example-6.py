"""Projection lens, 14 elements, focal length 1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d9, d27
    1: (1.889, 3.984, 0.01074368),
    2: (2.065, 3.808, 0.01088116),
    3: (2.193, 3.68, 0.0111166),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12
    1: (-0.2, 0.01635, 0.0008594, -0.0003438, -1.734e-05, 1.141e-05, -7.518e-07, -5.515e-08, 5.611e-09, 4.969e-10, -5.53e-11),
    2: (-3.798, 0.01828, 0.000371, -0.0003349, 3.104e-06, -1.08e-06, -3.261e-07, 7.753e-08, 5.911e-09, -3.111e-10, -6.66e-11),
    17: (0.0, 0.0, 0.0118, -0.01247, 0.0009643, 0.008025, -0.004912, 0.000423, 0.0002589, 0.0, 0.0),
    18: (0.0, 0.0, 0.01852, -0.02109, 0.01679, -0.008709, 0.003963, -0.001641, 0.0002897, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d9, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (-12.363, 1.108, 1.491),  # 1
        (36.144, 2.147, None),
        (7.325, 0.45, 1.773),
        (3.707, 1.332, None),
        (11.404, 0.346, 1.847),  # 5
        (2.762, d6, None),
        (-5.529, 0.26, 1.623),
        (4.736, 0.94, 1.673),
        (-9.418, d9, None),
        (20.499, 0.643, 1.581),  # 10
        (-14.07, 0.519, None),
        (INF, 2.14, None),
        (3.573, 0.963, 1.728),
        (-3.165, 0.173, 1.804),
        (2.23, 1.27, 1.497),  # 15
        (-3.938, 0.052, None),
        (-5.652, 0.467, 1.51),
        (-7.174, 0.052, None),
        (-130.959, 1.031, 1.487),
        (-2.799, 0.173, 1.847),  # 20
        (6.308, 1.425, 1.497),
        (-3.147, 0.052, None),
        (9.885, 0.973, 1.497),
        (-7.742, 1.149, None),
        (INF, 4.015, 1.639),  # 25
        (INF, 0.19, 1.487),
        (INF, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7663806B2/example-6")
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
