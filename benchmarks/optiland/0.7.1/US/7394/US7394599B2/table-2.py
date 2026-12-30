"""Zoom projection lens, 15 elements, 15.9 to 30.85 mm, f/2.29 to 3.09. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17  # not given in the patent
EPD = 0.8  # no value depends on it

POSITIONS = {  # d2, d13, d25, d29
    1: (1.03, 25.79, 34.0, 0.4928515),
    2: (5.06, 9.41, 46.37, 0.5251039),
    3: (1.04, 1.07, 58.73, 0.5108317),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-135.779, 5.91115e-05, -2.04333e-07, 1.52117e-09, -7.14489e-12, 2.12959e-14),
    20: (-29.2739, 2.37252e-05, 5.23166e-09, -6.51162e-11, 0.0, 0.0),
}  # fmt: skip


def rows(d2, d13, d25, d29):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (180.552, 2.5, 1.5168),  # 1
        (-274.865, d2, None),
        (96.322, 2.0, 1.7433),
        (14.175, 5.46, None),
        (-34.467, 3.93, 1.8042),  # 5
        (35.359, 4.27, 1.68893),
        (-32.193, 2.17, None),
        (-13.144, 2.64, 1.72916),
        (-24.544, 0.2, None),
        (139.174, 4.0, 1.717),  # 10
        (-28.178, 0.69, None),
        (-22.137, 2.0, 1.713),
        (-43.085, d13, None),
        (27.897, 5.42, 1.497),
        (-83.253, 0.2, None),  # 15
        (35.835, 2.73, 1.48749),
        (89.125, 8.18, None),
        (-28.974, 1.0, 1.834),
        (23.145, 4.63, 1.60602),
        (-132.559, 0.21, None),  # 20
        (47.686, 5.38, 1.7495),
        (-32.093, 1.01, None),
        (-137.752, 1.2, 1.834),
        (21.78, 8.46, 1.48749),
        (-27.807, d25, None),  # 25
        (-100.0, 3.0, 1.7725),
        (-44.0, 0.63, None),
        (INF, 3.0, 1.48745),
        (INF, d29, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7394599B2/table-2")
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
