"""Zoom lens, 4 elements, 2.3 to 5.6 mm, f/2.95 to 4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.12  # no value depends on it

POSITIONS = {  # d2, d7, d9
    1: (10.247, 0.7, 1.493436),
    2: (3.184, 1.765, 1.508869),
    3: (1.0, 2.596, 1.471533),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -0.00097582, 0.00032128, -2.5843e-05, 5.9428e-07),
    2: (0.0, -0.0022569, 0.00054823, -7.9189e-05, 0.0),
    3: (0.0, -0.0019115, -0.00037996, 2.6434e-05, 0.0),
    5: (0.0, -0.038606, 0.059438, -0.058858, 0.0),
    6: (0.0, 0.0017925, -0.0096541, -0.0071627, 0.0),
}  # fmt: skip


def rows(d2, d7, d9):
    """Surfaces 1 to 9: radius, thickness, index."""
    return [
        (23.363, 1.2, 1.522),  # 1
        (3.48, d2, None),
        (3.586, 4.0, 1.5834),
        (2.8, 0.113, None),
        (3.426, 1.3, 1.522),  # 5
        (-2.9, 0.3, None),
        (INF, d7, None),
        (INF, 1.64, 1.5168),
        (INF, d9, None),  # 9
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6515805B2/example-4")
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
