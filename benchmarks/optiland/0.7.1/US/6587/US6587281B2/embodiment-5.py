"""Zoom lens, 11 elements, 5.946 to 57.82 mm, f/3.02 to 2.98. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.3  # no value depends on it

POSITIONS = {  # d5, d10, d16, d20
    1: (0.05, 23.7, 6.28, 3.41),
    2: (13.8, 9.94, 3.16, 6.55),
    3: (22.76, 1.0, 5.55, 4.13),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (2.004, -0.000414579, -6.98863e-06, -2.40722e-07),
    19: (0.489, -0.000455746, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d10, d16, d20):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (53.691, 1.09, 1.84666),  # 1
        (29.532, 9.27, 1.6968),
        (279.317, 0.1, None),
        (30.637, 5.62, 1.72916),
        (75.171, d5, None),  # 5
        (21.286, 1.02, 1.8061),
        (8.351, 6.0, None),
        (-12.326, 1.06, 1.64),
        (10.569, 2.67, 1.84666),
        (45.176, d10, None),  # 10
        (INF, 0.87, None),
        (9.53, 1.97, 1.58913),
        (-83.491, 1.36, None),
        (6.084, 1.55, 1.6516),
        (9.111, 1.04, 1.84666),  # 15
        (4.439, d16, None),
        (-21.013, 0.96, 1.80518),
        (-208.853, 0.1, None),
        (8.721, 2.79, 1.58913),
        (-15.816, d20, None),  # 20
        (INF, 0.8, 1.51633),
        (INF, 1.49, 1.54771),
        (INF, 0.8, None),
        (INF, 0.75, 1.51633),
        (INF, 1.2, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6587281B2/embodiment-5")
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
