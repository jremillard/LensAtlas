"""Eyepiece for an electronic viewfinder, 3 elements, 16.25 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.81  # no value depends on it

POSITIONS = {  # d3, d9
    1: (2.356, 1.296),
    2: (2.653, 1.0),
    3: (2.888, 0.765),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, 0.000141723, 8.71566e-07, 0.0, 0.0),
    6: (-1.58996, -4.43891e-05, 0.0, 0.0, 0.0),
    8: (0.0, -0.00021638, 1.23073e-06, 0.0, 0.0),
    9: (-2.37653, 0.000280757, -6.01656e-06, 7.36244e-08, -3.23183e-10),
}  # fmt: skip


def rows(d3, d9):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (INF, 1.2, 1.5168),  # 1
        (INF, 4.0, None),
        (INF, d3, None),
        (360.5328, 3.98, 1.85135),
        (-10.741, 3.4941, None),  # 5
        (-3.9583, 2.7, 1.6355),
        (-24.0245, 1.1973, None),
        (15.7773, 1.5013, 1.5348),
        (-8.5918, d9, None),
        (INF, 0.8, 1.49171),  # 10
        (INF, 19.0, None),
        (INF, 0.0, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12055703B2/example-7")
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
out["dioptre_1"] = None  # this program cannot calculate it
out["dioptre_2"] = None  # this program cannot calculate it
out["dioptre_3"] = None  # this program cannot calculate it
print(json.dumps(out))
