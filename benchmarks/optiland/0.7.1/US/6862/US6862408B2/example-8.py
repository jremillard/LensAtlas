"""Zoom lens, 4 elements, 4.602 to 13.499 mm, f/3.18 to 4.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.23  # no value depends on it

POSITIONS = {  # d4, d9
    1: (18.24, 6.93),
    2: (7.64, 9.42),
    3: (1.8, 13.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (1.0, 0.0009943, -1.78716e-05, 1.02248e-07, 9.42736e-14),
    2: (-0.354, -1.03647e-09, 4.10242e-05, -1.41162e-06, 8.3075e-14),
    3: (-1.944, 2.28074e-05, 2.40815e-11, 3.19088e-10, -1.9926e-12),
    4: (-0.002, -0.000504587, -8.52842e-06, -6.20027e-12, -8.50488e-13),
    6: (-0.816, 2.77495e-08, 1.01467e-07, -1.01668e-05, 5.38886e-08),
    7: (0.001, 0.00230715, -0.000718727, 6.6289e-05, -2.13592e-06),
    8: (-9001285239.73, 0.00843472, -0.000810855, 5.82965e-05, -8.91948e-07),
    9: (-0.031, 0.0102466, -2.25829e-08, 3.60456e-09, 5.29958e-06),
}  # fmt: skip


def rows(d4, d9):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (-728766774.65, 1.2, 1.79952),  # 1
        (5.056, 1.98, None),
        (5.667, 1.7, 1.82114),
        (9.397, d4, None),
        (INF, 0.8, None),  # 5
        (3.929, 2.93, 1.497),
        (-9.956, 0.1, None),
        (405054.351, 0.8, 1.82114),
        (9.89, d9, None),
        (INF, 0.96, 1.54771),  # 10
        (INF, 0.6, None),
        (INF, 0.5, 1.51633),
        (INF, 0.99, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6862408B2/example-8")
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
