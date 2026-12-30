"""Zoom lens, 14 elements, 28.84 to 101.48 mm, f/3.6 to 8.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d8, d10, d19, d25
    1: (8.23, 0.8, 2.6, 12.21, 5.235879),
    2: (4.52, 4.51, 11.64, 5.69, 21.836252),
    3: (0.96, 8.07, 21.21, 0.79, 48.584037),
}

ASPHERES = {  # surface: K, A4, A6, A8
    19: (-0.337, 1.15e-05, -2.6e-08, -2.6e-10),
}  # fmt: skip


def rows(d5, d8, d10, d19, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (-107.63, 1.3, 1.804),  # 1
        (29.11, 3.5, 1.80518),
        (188.37, 0.38, None),
        (248.08, 1.1, 1.60342),
        (33.55, d5, None),  # 5
        (33.4, 1.0, 1.84666),
        (19.67, 2.7, 1.48749),
        (-176.19, d8, None),
        (29.75, 2.8, 1.56873),
        (-53.64, d10, None),  # 10
        (-19.54, 0.87, 1.64769),
        (-93.56, 1.0, None),
        (INF, 1.0, None),
        (-57.06, 0.78, 1.48749),
        (36.54, 2.1, 1.84666),  # 15
        (-45.52, 4.85, None),
        (34.65, 1.1, 1.84666),
        (12.82, 5.5, 1.58313),
        (-23.25, d19, None),
        (-33.52, 3.0, 1.84666),  # 20
        (-17.94, 0.15, None),
        (-20.79, 1.3, 1.83481),
        (-171.17, 4.39, None),
        (-17.91, 1.5, 1.7859),
        (-73.32, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5691851A/example-1")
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
