"""Zoom lens, 6 elements, 30.5 to 87 mm, f/4.26 to 12.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d7, d11, d13
    1: (0.255, 2.533, 11.849, 7.003),
    2: (3.818, 5.007, 5.812, 22.483),
    3: (5.665, 7.971, 1.0, 49.976),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, 0.000129274, 1.10773e-07, 8.7809e-09, 1.04715e-10),
    12: (-0.6189, 7.01015e-05, -2.35355e-07, 4.25966e-09, -4.07875e-11),
}  # fmt: skip


def rows(d4, d7, d11, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (-33.415, 2.0, 1.84666),  # 1
        (147.224, 0.1, None),
        (25.297, 3.469, 1.55963),
        (-68.702, d4, None),
        (17.24, 2.693, 1.84666),  # 5
        (35.617, 3.19, None),
        (INF, d7, None),
        (-12.397, 2.166, 1.84666),
        (-22.647, 0.905, None),
        (44.141, 3.249, 1.52542),  # 10
        (-13.534, d11, None),
        (-12.025, 1.5, 1.52542),
        (73.816, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6411443B1/embodiment-1")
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
