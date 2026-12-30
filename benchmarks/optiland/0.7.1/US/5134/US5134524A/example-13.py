"""Zoom lens, 9 elements, 1 to 5.56 mm, f/1.8 to 2.4. Optiland 0.7.1.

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

POSITIONS = {  # d5, d10, d13, d19
    1: (0.07, 1.86, 1.02, 0.942403),
    2: (1.82, 0.8, 0.72, 1.240801),
    3: (2.84, 0.17, 1.07, 0.894428),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, -0.05039, -0.01106, -0.008906),
    17: (0.0, 0.015173, -0.0002283, -0.1239),
}  # fmt: skip


def rows(d5, d10, d13, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (9.344, 0.139, 1.80518),  # 1
        (3.763, 0.494, 1.60311),
        (-19.161, 0.021, None),
        (2.839, 0.322, 1.61271),
        (7.726, d5, None),  # 5
        (5.496, 0.086, 1.7495),
        (0.772, 0.308, None),
        (-1.09, 0.086, 1.53172),
        (1.229, 0.247, 1.84666),
        (-5.94, d10, None),  # 10
        (INF, 0.082, None),
        (1.647, 0.301, 1.51633),
        (-11.28, d13, None),
        (2.141, 0.086, 1.84666),
        (1.003, 0.016, None),  # 15
        (1.062, 0.462, 1.60311),
        (-2.433, 0.537, None),
        (INF, 0.645, 1.51633),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5134524A/example-13")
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
