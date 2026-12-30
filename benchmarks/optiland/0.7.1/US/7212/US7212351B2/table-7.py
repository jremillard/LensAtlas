"""Zoom lens, 5 elements, 6.464 to 18.42 mm, f/3.33 to 5.62. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.32  # no value depends on it

POSITIONS = {  # d4, d8, d10
    1: (11.236, 5.859, 2.143),
    2: (4.782, 5.907, 4.576),
    3: (0.225, 5.871, 9.755),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -0.00041673, -4.5309e-05, 2.0852e-06, -1.952e-07),
    6: (0.0, -0.00078656, -9.4142e-05, 1.0613e-05, -3e-07),
    9: (-0.9738, -0.0042198, -0.00015162, -6.3744e-05, 5.736e-06),
}  # fmt: skip


def rows(d4, d8, d10):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (-1509.343, 1.0, 1.8061),  # 1
        (4.505, 0.814, None),
        (6.136, 1.9, 1.7552),
        (23.672, d4, None),
        (INF, 0.0, None),  # 5
        (5.02, 2.3, 1.497),
        (-4.305, 0.7, 1.90366),
        (-6.592, d8, None),
        (-3.141, 1.0, 1.6935),
        (-4.676, d10, None),  # 10
        (INF, 0.86, 1.53996),
        (INF, 0.27, None),
        (INF, 0.5, 1.51633),
        (INF, 0.68, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7212351B2/table-7")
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
