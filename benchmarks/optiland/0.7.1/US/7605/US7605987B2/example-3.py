"""Zoom lens, 9 elements, 6.62 to 45.31 mm, f/3.35 to 5.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.33  # no value depends on it

POSITIONS = {  # d4, d10, d16, d18
    1: (0.51, 14.63, 4.4, 4.78),
    2: (6.44, 7.65, 9.94, 5.28),
    3: (11.68, 0.89, 14.45, 2.97),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (0.0, 3.39461e-05, -3.65869e-08, -1.82128e-10, 1.98803e-12, 0.0),
    5: (0.0, 0.000546881, -5.7679e-06, 9.86193e-08, -4.64292e-10, 0.0),
    12: (0.0, -0.00108257, 2.98331e-06, -5.81809e-06, 5.17844e-07, 0.0),
    13: (0.0, 0.00069358, 4.92321e-05, -9.09965e-06, 1.09484e-06, 0.0),
    17: (0.0, 0.000146053, 9.29281e-06, -4.6644e-07, 1.39988e-08, -2.18032e-10),
}  # fmt: skip


def rows(d4, d10, d16, d18):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (50.0, 0.8, 1.94595),  # 1
        (25.384, 0.15, None),
        (17.78, 3.27, 1.7433),
        (-43.588, d4, None),
        (-16.052, 0.9, 1.52542),  # 5
        (23.822, 1.59, None),
        (-12.053, 0.65, 1.883),
        (11.258, 0.26, None),
        (14.897, 1.8, 1.94595),
        (-129.545, d10, None),  # 10
        (INF, 0.5, None),
        (4.388, 2.26, 1.58313),
        (-20.81, 0.15, None),
        (6.227, 1.0, 1.48749),
        (6.99, 0.45, 2.00069),  # 15
        (3.277, d16, None),
        (21.235, 2.9, 1.52542),
        (-15.314, d18, None),
        (INF, 0.5, 1.51633),
        (INF, 0.5, None),  # 20
        (INF, 0.5, 1.51633),
        (INF, 0.37, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7605987B2/example-3")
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
