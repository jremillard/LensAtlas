"""Projection zoom lens, 9 elements, 5.18 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.26  # no value depends on it

POSITIONS = {  # d6
    1: (31.23,),
    2: (31.1,),
    3: (31.44,),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.0, 2.0387e-05, -1.4715e-08, 5.0859e-12, 1.2408e-15),
    2: (0.0, 9.305e-06, 5.6709e-08, -1.1147e-10, 0.0),
    13: (-0.1906, -2.2445e-05, 9.7313e-08, -1.3733e-10, 0.0),
    14: (-3.3181, -1.2712e-05, 8.4564e-08, -3.897e-11, 0.0),
}  # fmt: skip


def rows(d6):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (201.858, 3.0, 1.53116),  # 1
        (26.632, 14.01, None),
        (68.81, 1.8, 1.8515),
        (15.146, 10.67, None),
        (-49.175, 2.0, 1.84666),  # 5
        (-291.448, d6, None),
        (44.62, 3.8, 1.84666),
        (-164.721, 8.0, None),
        (INF, 13.29, None),
        (-63.936, 4.5, 1.48749),  # 10
        (-12.748, 1.2, 1.8515),
        (-49.09, 3.19, None),
        (25.453, 6.6, 1.497),
        (-21.798, 0.1, None),
        (85.491, 1.0, 1.85025),  # 15
        (15.706, 8.5, 1.59522),
        (-32.547, 3.0, None),
        (INF, 23.0, 1.51633),
        (INF, 3.0, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11550132B2/example-5")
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
