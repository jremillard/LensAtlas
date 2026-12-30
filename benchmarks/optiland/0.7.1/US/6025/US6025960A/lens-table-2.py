"""Zoom lens, 8 elements, 27.8 to 97 mm, f/4.6 to 10.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d11, d15
    1: (2.0605, 11.9074, 6.179911),
    2: (8.1501, 5.3395, 24.051312),
    3: (11.8371, 1.0667, 56.725281),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (-0.324, 8.6695e-05, -2.0296e-08, -3.1135e-09, 2.8285e-11),
    12: (0.4419, 7.5982e-05, 3.7884e-08, 2.3063e-10, 0.0),
}  # fmt: skip


def rows(d4, d11, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (-43.8047, 1.5186, 1.84666),  # 1
        (-144.4699, 0.3097, None),
        (17.9849, 2.8109, 1.51823),
        (-85.1026, d4, None),
        (-14.9466, 1.1656, 1.697),  # 5
        (19.0291, 1.6063, 1.78472),
        (-116.7181, 1.1472, None),
        (INF, 2.0352, None),
        (19.8823, 1.3056, 1.78472),
        (10.3368, 3.8241, 1.63246),  # 10
        (-16.4492, d11, None),
        (-15.666, 2.7307, 1.71736),
        (-12.5066, 0.808, None),
        (-11.4608, 1.225, 1.63246),
        (65.7821, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6025960A/lens-table-2")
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
