"""Zoom lens, 10 elements, 6.68 to 50.4 mm, f/1.63 to 1.73. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.33  # no value depends on it

POSITIONS = {  # d5, d11, d12, d20, d22
    1: (27.544, 1.5, 8.4, 6.0, 5.049445),
    2: (14.387, 14.657, 6.058, 8.342, 5.050314),
    3: (1.0, 28.044, 8.732, 5.668, 5.050269),
}

ASPHERES = {  # surface: K, A4, A6, A8
    20: (0.0, 0.00033194, 1.4137e-06, 6.3625e-08),
}  # fmt: skip


def rows(d5, d11, d12, d20, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (60.241, 1.7, 1.84666),  # 1
        (32.362, 5.1, 1.691),
        (249.03, 0.1, None),
        (30.28, 3.4, 1.691),
        (76.719, d5, None),  # 5
        (45.455, 1.0, 1.805),
        (10.307, 3.7, None),
        (-40.204, 1.0, 1.7725),
        (12.369, 1.4, None),
        (15.377, 2.8, 1.80518),  # 10
        (211.329, d11, None),
        (INF, d12, None),
        (12.687, 4.2, 1.60311),
        (125.22, 0.1, None),
        (12.581, 3.2, 1.67),  # 15
        (41.848, 0.55, None),
        (209.814, 1.4, 1.84666),
        (12.187, 1.3, None),
        (13.275, 2.2, 1.58913),
        (163.36, d20, None),  # 20
        (INF, 4.0, 1.5168),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5543970A/embodiment-35")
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
