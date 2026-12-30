"""Zoom lens, 9 elements, 6.5 to 13 mm, f/2.8 to 4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.32  # no value depends on it

POSITIONS = {  # d6, d14, d16, d18
    1: (11.16, 2.68, 5.11, 1.481773),
    2: (6.39, 11.54, 1.16, 1.477119),
    3: (1.93, 13.96, 2.01, 1.476638),
}

ASPHERES = {  # surface: K, A2, A4, A6, A8, A10, A12
    2: (0.0, -0.00584197, -0.000649263, -8.82664e-07, -6.81704e-07, 1.92883e-08, -3.72731e-10),
    8: (0.0, 0.0181677, -6.77949e-05, 5.27603e-06, -4.38664e-08, -2.03598e-09, 0.0),
    15: (0.0, 0.0, -0.000277373, 2.57879e-05, -1.85356e-06, 4.94452e-08, 0.0),
}  # fmt: skip


def rows(d6, d14, d16, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (66.701, 1.0, 1.49171),  # 1
        (6.338, 1.64, None),
        (44.211, 0.8, 1.804),
        (7.579, 0.89, None),
        (9.062, 2.2, 1.58306),  # 5
        (-52.336, d6, None),
        (INF, 0.0, None),
        (6.295, 2.2, 1.49171),
        (-22.489, 1.14, None),
        (-10.437, 0.9, 1.58306),  # 10
        (5.764, 0.65, None),
        (40.47, 0.5, 1.58306),
        (8.079, 2.0, 1.804),
        (-11.487, d14, None),
        (18.841, 1.6, 1.49171),  # 15
        (-107.205, d16, None),
        (INF, 2.8, 1.51633),
        (INF, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6735020B2/example-3")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [*terms],  # starts with r^2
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
