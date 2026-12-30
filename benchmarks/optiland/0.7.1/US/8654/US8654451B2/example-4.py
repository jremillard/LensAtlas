"""Zoom lens, 10 elements, 2.89 to 7.81 mm, f/1.38 to 2.18. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.14  # no value depends on it

POSITIONS = {  # d9, d10, d19
    1: (17.1, 8.56, 1.0),
    2: (1.67, 1.42, 8.14),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    11: (-1.0, 2.4731528e-05, -0.00014767865, 1.2847457e-05, -2.0140639e-06, -1.5435412e-07, -3.2362239e-09, 2.2106502e-09, -1.2205481e-10, -6.3333639e-14, -7.0882731e-13, -1.1822955e-14, -8.3289647e-15, -3.763946e-15, -1.1749231e-15, -5.860995e-17, 2.1872059e-17, 1.8959254e-18, 3.020769e-19),
    12: (-1.0, 1.8590957e-05, 0.00015466911, 2.4768486e-06, 9.8925372e-07, -6.5535922e-07, 6.5461995e-08, -1.7615358e-09, 4.9113926e-11, 2.4295615e-13, -5.6507494e-14, -9.7015623e-15, -2.2335941e-16, -2.5893401e-17, -5.7284309e-16, -3.0890818e-16, 5.1693973e-17, 2.2419712e-18, 1.0512788e-19),
}  # fmt: skip


def rows(d9, d10, d19):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (45.0007, 1.3, 1.71736),  # 1
        (10.5812, 3.75, None),
        (INF, 0.86, 1.8),
        (9.9517, 3.0, None),
        (-39.8104, 0.84, 1.51742),  # 5
        (13.3628, 3.35, 1.92286),
        (-68.9983, 1.08, None),
        (-15.6001, 1.2, 1.56883),
        (-26.4997, d9, None),
        (INF, d10, None),  # 10
        (14.3963, 3.78, 1.56868),
        (-18.7999, 0.21, None),
        (136.6379, 0.76, 1.56732),
        (16.9648, 1.31, None),
        (16.8005, 4.15, 1.497),  # 15
        (-12.205, 0.27, None),
        (36.9909, 1.0, 1.90366),
        (7.1885, 4.06, 1.497),
        (-25.4051, d19, None),
        (INF, 1.5, 1.51633),  # 20
        (INF, 6.35, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8654451B2/example-4")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
print(json.dumps(out))
