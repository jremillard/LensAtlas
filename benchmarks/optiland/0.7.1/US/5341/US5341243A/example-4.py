"""Zoom lens, 13 elements, 1 to 7.6 mm, f/1.45 to 1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d15, d24
    1: (0.21, 2.65, 1.17, 1.930613),
    2: (2.69, 1.3, 1.01, 2.089587),
    3: (4.35, 0.4, 1.61, 1.485029),
}

ASPHERES = {  # surface: K, A4, A6, A8
    14: (0.0, -0.03507, 0.0053129, -0.0089712),
}  # fmt: skip


def rows(d5, d10, d15, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (10.079, 0.226, 1.80518),  # 1
        (4.786, 0.905, 1.51633),
        (-33.682, 0.037, None),
        (4.638, 0.641, 1.65844),
        (20.641, d5, None),  # 5
        (9.579, 0.132, 1.8061),
        (1.124, 0.455, None),
        (-1.667, 0.132, 1.51742),
        (1.667, 0.396, 1.80518),
        (-8.681, d10, None),  # 10
        (INF, 0.283, None),
        (2.156, 0.132, 1.80518),
        (1.626, 0.247, None),
        (1.4703, 0.415, 1.58313),
        (2.288, d15, None),  # 15
        (7.57, 0.132, 1.84666),
        (2.883, 0.185, None),
        (14.84, 0.603, 1.51633),
        (-2.613, 0.028, None),
        (3.064, 0.83, 1.60311),  # 20
        (-2.766, 0.132, 1.84666),
        (-3.696, 0.566, None),
        (INF, 0.754, 1.51633),
        (INF, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5341243A/example-4")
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
