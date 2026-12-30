"""Zoom lens, 8 elements, 4.33 to 10.28 mm, f/2.7 to 4.03. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.22  # no value depends on it

POSITIONS = {  # d6, d13, d15, d17
    1: (11.84, 1.66, 3.306, 0.9998407),
    2: (5.63, 5.16, 3.072, 0.9998803),
    3: (1.53, 10.57, 2.665, 0.999552),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    4: (0.0, -0.0011834, -5.15513e-05, 2.55275e-06, -2.44284e-07, -3.45686e-09, 1.00396e-09, -4.09624e-11, 2.60442e-13),
    8: (0.0, -0.000206641, -6.64406e-06, 1.79604e-06, -1.275e-07, 0.0, 0.0, 0.0, 0.0),
    13: (0.0, 0.00100672, 5.7766e-05, -1.3511e-06, 4.73799e-07, 0.0, 0.0, 0.0, 0.0),
    14: (0.0, -0.000240787, 3.74286e-05, -3.77197e-06, 1.38975e-07, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d13, d15, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (26.338, 1.0, 1.7725),  # 1
        (5.957, 1.15, None),
        (11.354, 1.0, 1.7433),
        (4.8, 1.68, None),
        (9.326, 1.89, 1.74077),  # 5
        (76.543, d6, None),
        (INF, 1.0, None),
        (5.24, 2.97, 1.72342),
        (-17.637, 0.2, None),
        (-11.727, 0.81, 1.80518),  # 10
        (5.109, 0.17, None),
        (6.368, 2.5, 1.5168),
        (-10.112, d13, None),
        (13.474, 1.6, 1.48749),
        (164.596, d15, None),  # 15
        (INF, 3.25, 1.5168),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6771433B2/embodiment-10")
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
