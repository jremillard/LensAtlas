"""Zoom lens, 9 elements, 8.2 to 23.2 mm, f/2.8 to 5.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.41  # no value depends on it

POSITIONS = {  # d2, d8, d11, d18, d22
    1: (2.145, 10.63, 10.622, 5.415, -0.003335),
    2: (11.429, 1.346, 2.553, 13.484, -0.006383),
    3: (11.249, 1.526, 0.943, 15.094, -0.007123),
}

ASPHERES = {  # surface: K, A4, A6, A8
    17: (0.0, -0.0007078, -9.649e-06, -6.666e-08),
}  # fmt: skip


def rows(d2, d8, d11, d18, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (25.767, 4.702, 1.48749),  # 1
        (291.119, d2, None),
        (45.594, 1.4, 1.834),
        (7.88, 3.737, None),
        (-40.221, 1.3, 1.804),  # 5
        (21.809, 0.701, None),
        (15.136, 3.2, 1.80518),
        (-159.484, d8, None),
        (INF, 10.0, 1.51633),
        (INF, 1.0, None),  # 10
        (INF, d11, None),
        (9.145, 2.779, 1.497),
        (-73.091, 0.1, None),
        (8.614, 2.611, 1.48749),
        (930.807, 1.2, 1.84666),  # 15
        (17.387, 1.369, None),
        (20.141, 1.3, 1.6691),
        (7.982, d18, None),
        (-42.809, 2.0, 1.7847),
        (-17.73, 5.0, None),  # 20
        (INF, 3.79, 1.51633),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6333823B1/embodiment-10")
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
