"""Zoom lens, 7 elements, 5.1 to 19.7 mm, f/2.6 to 5.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.26  # no value depends on it

POSITIONS = {  # d6, d11, d13, d17
    1: (17.77, 3.73, 2.52, 0.60332),
    2: (12.42, 4.78, 2.9, 0.595809),
    3: (8.37, 8.09, 2.4, 0.60464),
    4: (5.23, 12.33, 1.87, 0.617574),
    5: (2.36, 19.15, 1.4, 0.634016),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.0, -0.0012253, 4.937e-05, -6.5575e-07, 0.0),
    4: (-1.0, -0.0013716, 5.1331e-05, -7.9703e-07, -2.3075e-10),
    7: (-1.0, 1.3698e-06, 9.698e-06, -8.3521e-07, 0.0),
    8: (-1.0, 0.00014378, 1.3208e-05, -1.4593e-06, 0.0),
    12: (-1.0, -0.0001581, 3.8927e-05, -1.1704e-06, 8.4406e-09),
    13: (-1.0, 3.2188e-05, 1.1336e-05, 6.7536e-07, -3.3338e-08),
}  # fmt: skip


def rows(d6, d11, d13, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (40.762, 0.7, 1.7725),  # 1
        (6.964, 3.0, None),
        (58.372, 0.8, 1.54358),
        (27.33, 0.1, None),
        (15.729, 1.4, 1.94595),  # 5
        (27.891, d6, None),
        (6.173, 1.98, 1.58989),
        (-19.384, 0.1, None),
        (7.016, 1.72, 1.7725),
        (-12.396, 1.0, 1.8061),  # 10
        (3.537, d11, None),
        (32.79, 2.0, 1.54358),
        (-13.104, d13, None),
        (INF, 0.5, 1.51633),
        (INF, 0.51, None),  # 15
        (INF, 0.5, 1.51633),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7957071B2/embodiment-4")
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
print(json.dumps(out))
