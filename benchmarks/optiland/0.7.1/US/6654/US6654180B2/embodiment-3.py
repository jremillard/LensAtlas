"""Zoom lens, 5 elements, 6.06 to 11.21 mm, f/3.3 to 4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.3  # no value depends on it

POSITIONS = {  # d4, d11, d13
    1: (9.524, 7.827, 0.0006869112),
    2: (5.254, 9.499, 0.0004702765),
    3: (2.112, 11.775, 0.0001809489),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-4.68083, 0.000362433, 4.36244e-07, 3.61685e-07, -6.56129e-09),
    6: (-0.9105054, 0.000411495, -1.87979e-05, -3.49109e-06, -2.32073e-08),
    7: (0.40135, 0.000893866, -0.000147881, 8.70091e-06, 3.59366e-08),
}  # fmt: skip


def rows(d4, d11, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (20.65, 0.85, 1.80348),  # 1
        (4.1836, 1.71705, None),
        (5.5146, 1.6, 1.84667),
        (7.8945, d4, None),
        (INF, 0.8, None),  # 5
        (4.2463, 1.5, 1.69078),
        (-32.8833, 0.14437, None),
        (8.8085, 0.66366, 1.84667),
        (3.5, 2.176, None),
        (20.3472, 1.4, 1.48749),  # 10
        (-11.4698, d11, None),
        (INF, 1.3, 1.5168),
        (INF, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6654180B2/embodiment-3")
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
