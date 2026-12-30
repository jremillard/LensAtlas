"""Zoom lens, 12 elements, 1 to 9.57 mm, f/1.85 to 2.01. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d19, d24
    1: (0.14, 3.29, 0.89, 0.6340035),
    2: (2.57, 0.86, 0.42, 1.112104),
    3: (3.26, 0.18, 1.23, 0.2876212),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    11: (-1.23771, 0.00141333, 0.01867, -0.0259136, 0.0509119, 0.00693038, -0.0558759, 0.0, 0.0256279),
    16: (0.540518, 0.0, -0.00877131, 0.0, 0.00751739, 0.0, -0.00919106, 0.0, 0.00379417),
}  # fmt: skip


def rows(d5, d10, d19, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (10.61, 0.24, 1.84666),  # 1
        (4.621, 1.16, 1.603112),
        (-30.097, 0.04, None),
        (4.011, 0.71, 1.772499),
        (11.86, d5, None),  # 5
        (11.701, 0.14, 1.882997),
        (1.172, 0.61, None),
        (-2.18, 0.14, 1.518229),
        (1.644, 0.44, 1.84666),
        (12.783, d10, None),  # 10
        (1.548, 0.48, 1.583126),
        (8.572, 0.24, None),
        (INF, 0.05, None),
        (2.237, 0.14, 1.84666),
        (1.409, 0.72, None),  # 15
        (3.602, 0.53, 1.583126),
        (-4.741, 0.14, 1.805181),
        (-8.206, 0.24, None),
        (INF, d19, None),
        (2.627, 0.76, 1.696797),  # 20
        (-1.906, 0.12, 1.84666),
        (-6.931, 0.48, None),
        (INF, 0.54, 1.51633),
        (INF, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7023624B2/embodiment-5")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
