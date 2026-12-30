"""Zoom lens, 6 elements, 30.5 to 87 mm, f/4.69 to 10.36. Optiland 0.7.1.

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
    1: (1.779, 3.459, 11.602, 6.999),
    2: (7.191, 1.892, 6.098, 23.224),
    3: (16.524, 5.052, 1.053, 44.07),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -0.000118339, -9.04268e-07, 3.98631e-08, 0.0),
    11: (0.0, 5.31821e-05, -3.78901e-07, 1.47543e-08, 0.0),
    12: (-0.548, 0.000111357, 5.01932e-07, -1.00759e-08, 4.60521e-11),
}  # fmt: skip


def rows(d4, d7, d11, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (-32.463, 2.0, 1.76182),  # 1
        (-59.59, 0.1, None),
        (18.025, 3.096, 1.60311),
        (56.28, d4, None),
        (-22.857, 4.075, 1.52542),  # 5
        (-16.117, 0.2, None),
        (INF, d7, None),
        (60.548, 2.803, 1.84666),
        (36.519, 1.201, None),
        (-1796.395, 2.79, 1.51633),  # 10
        (-14.086, d11, None),
        (-12.913, 1.5, 1.48749),
        (46.171, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6014265A/embodiment-3")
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
