"""Zoom lens, 10 elements, 6.9 to 38.799 mm, f/1.44 to 2.17. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.34  # no value depends on it

POSITIONS = {  # d5, d10, d17, d19, d21
    1: (0.6, 8.329, 4.044, 3.464, 0.1243633),
    2: (9.34, 3.958, 2.5, 5.008, 0.1253802),
    3: (15.258, 1.0, 5.508, 2.0, 0.123626),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, -0.00025905, -2.3436e-06, 6.2261e-09),
    18: (0.0, -0.0003954, -6.9335e-06, -1.1826e-08),
}  # fmt: skip


def rows(d5, d10, d17, d19, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (33.6905, 1.2, 1.84666),  # 1
        (20.4286, 4.4, 1.60311),
        (-283.3472, 0.15, None),
        (20.9192, 3.1, 1.60311),
        (70.172, d5, None),  # 5
        (107.127, 0.8, 1.8061),
        (5.7148, 2.2, None),
        (-8.3221, 0.7, 1.60738),
        (7.8205, 2.1, 1.84666),
        (-126.6923, d10, None),  # 10
        (INF, 1.5, None),
        (9.2402, 3.8, 1.58913),
        (-62.7605, 0.15, None),
        (9.0124, 4.1, 1.58913),
        (-69.0295, 0.15, None),  # 15
        (26.1836, 0.8, 1.84666),
        (5.1686, d17, None),
        (6.7364, 4.0, 1.48749),
        (-21.1553, d19, None),
        (INF, 6.0, 1.51633),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5189558A/embodiment-7")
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
