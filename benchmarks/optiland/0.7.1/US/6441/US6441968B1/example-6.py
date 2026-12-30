"""Zoom lens for a video camera, f = 3.755 to 35.183 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.19  # no value depends on it

POSITIONS = {  # d5, d10, d17, d19
    1: (0.5, 9.187, 5.093, 1.0),
    2: (6.822, 2.865, 1.814, 4.28),
    3: (8.888, 0.799, 5.093, 1.0),
}

ASPHERES = {  # surface: K, A4, A6
    8: (0.263426, 0.000243103, -0.000123814),
    12: (-0.937764, -0.000616724, -3.27446e-06),
    13: (-5.45748, -4.81837e-06, -6.19896e-06),
    18: (0.941037, -0.000734661, -4.83295e-05),
}  # fmt: skip


def rows(d5, d10, d17, d19):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (34.006, 0.65, 1.80518),  # 1
        (13.288, 4.31, 1.60311),
        (-54.96, 0.15, None),
        (10.652, 2.25, 1.6968),
        (29.371, d5, None),  # 5
        (29.371, 0.5, 1.7725),
        (3.498, 1.75, None),
        (-5.069, 0.55, 1.66547),
        (3.903, 1.55, 1.80518),
        (132.168, d10, None),  # 10
        (INF, 0.85, None),
        (5.158, 2.9, 1.60602),
        (-8.496, 0.1, None),
        (20.423, 1.4, 1.60602),
        (-18.477, 0.15, None),  # 15
        (-60.039, 0.5, 1.84666),
        (4.807, d17, None),
        (6.345, 2.0, 1.5145),
        (-29.58, d19, None),
        (INF, 3.6, 1.51633),  # 20
        (INF, 1.075935, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6441968B1/example-6")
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
