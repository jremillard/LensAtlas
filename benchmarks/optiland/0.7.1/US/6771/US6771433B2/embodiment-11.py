"""Zoom lens, 8 elements, 4.33 to 10.28 mm, f/2.75 to 4.08. Optiland 0.7.1.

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

POSITIONS = {  # d6, d14, d16, d18
    1: (10.38, 1.45, 3.442, 0.999642),
    2: (5.12, 5.6, 2.939, 0.99995),
    3: (1.4, 10.98, 2.873, 1.000352),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    4: (0.0, -0.00136732, -6.93407e-05, -7.84082e-07, 2.83825e-07, -5.7812e-08, -7.22128e-10, 4.13152e-10, -1.85992e-11),
    8: (0.0, -0.000408236, -7.60989e-06, 7.45071e-07, -9.85596e-08, 0.0, 0.0, 0.0, 0.0),
    14: (0.0, 6.16408e-05, 4.52472e-06, 2.22316e-07, -1.94698e-08, 0.0, 0.0, 0.0, 0.0),
    15: (0.0, -0.000241112, 1.88581e-05, -1.48017e-06, 4.92294e-08, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d14, d16, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (18.512, 1.0, 1.7725),  # 1
        (6.948, 0.99, None),
        (13.261, 1.0, 1.7433),
        (4.13, 1.63, None),
        (7.992, 1.76, 1.84666),  # 5
        (21.77, d6, None),
        (INF, 1.0, None),
        (5.666, 3.23, 1.72342),
        (-10.575, 0.8, 1.80518),
        (5.648, 0.31, None),  # 10
        (11.807, 1.7, 1.5168),
        (-11.807, 0.1, None),
        (INF, 1.34, 1.5168),
        (-15.216, d14, None),
        (11.05, 1.64, 1.48749),  # 15
        (47.539, d16, None),
        (INF, 3.25, 1.5168),
        (INF, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6771433B2/embodiment-11")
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
