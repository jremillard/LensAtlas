"""Zoom lens, 10 elements, 29.06 to 78.24 mm, f/3.26 to 7.73. Optiland 0.7.1.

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

POSITIONS = {  # d6, d13, d19
    1: (10.43, 9.75, 8.471156),
    2: (5.17, 5.51, 23.17876),
    3: (0.6, 3.2, 44.13741),
}

ASPHERES = {  # surface: K, A4, A6
    10: (7.54213, 3.15571e-05, 2.18836e-07),
    14: (4.28313, 6.18115e-05, 4.35094e-07),
}  # fmt: skip


def rows(d6, d13, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (-53.003, 1.0, 1.7725),  # 1
        (55.097, 0.2, None),
        (28.754, 1.0, 1.8061),
        (15.468, 1.86, None),
        (19.039, 5.0, 1.6727),  # 5
        (111.927, d6, None),
        (21.925, 3.5, 1.51633),
        (-124.298, 0.3, None),
        (27.197, 1.5, 1.492),
        (32.606, 1.0, None),  # 10
        (90.111, 1.58, 1.80518),
        (19.39, 6.57, 1.51823),
        (-19.137, d13, None),
        (-34.537, 1.5, 1.492),
        (-37.893, 1.0, None),  # 15
        (-499.664, 5.5, 1.72825),
        (-33.715, 3.4, None),
        (-11.741, 1.2, 1.741),
        (230.627, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5175648A/example-7")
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
