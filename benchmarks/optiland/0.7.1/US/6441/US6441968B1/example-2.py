"""Zoom lens for a video camera, f = 3.755 to 35.24 mm. Optiland 0.7.1.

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

POSITIONS = {  # d5, d10, d16, d18
    1: (0.5, 9.187, 5.093, 1.0),
    2: (6.827, 2.86, 1.68, 4.413),
    3: (8.892, 0.795, 5.093, 1.0),
}

ASPHERES = {  # surface: K, A4, A6
    8: (0.0566822, 1.16326e-05, -1.41314e-05),
    12: (-0.938829, -0.000526277, -1.81524e-06),
    13: (-5.23097, -0.000107785, -3.52919e-06),
    17: (0.962758, -0.000743726, -4.91031e-05),
}  # fmt: skip


def rows(d5, d10, d16, d18):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (33.925, 0.65, 1.80518),  # 1
        (13.288, 4.3, 1.60311),
        (-54.773, 0.15, None),
        (10.67, 2.25, 1.6968),
        (29.63, d5, None),  # 5
        (29.63, 0.5, 1.7725),
        (3.425, 1.75, None),
        (-4.944, 0.55, 1.66547),
        (3.893, 1.55, 1.80518),
        (2045.699, d10, None),  # 10
        (INF, 0.85, None),
        (5.194, 2.9, 1.60602),
        (-8.915, 0.1, None),
        (10.666, 1.4, 1.60602),
        (67.732, 0.5, 1.84666),  # 15
        (4.616, d16, None),
        (6.474, 2.0, 1.5145),
        (-40.102, d18, None),
        (INF, 3.6, 1.51633),
        (INF, 1.025193, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6441968B1/example-2")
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
