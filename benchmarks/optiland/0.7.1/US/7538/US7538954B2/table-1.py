"""Zoom lens, 9 elements, 8 to 23.6 mm, f/2 to 4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.4  # no value depends on it

POSITIONS = {  # d6, d13, d16, d18
    1: (16.99, 5.47, 4.13, -0.021478),
    2: (7.11, 11.69, 3.58, -0.028089),
    3: (1.0, 22.14, 2.5, -0.059907),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (-0.79125, 3.4631e-06, -1.6126e-06, 1.202e-09, 2.2694e-11, -4.7834e-14),
    6: (-0.007711, -4.4893e-05, -1.6638e-06, 1.6028e-09, 9.9681e-11, -2.4372e-12),
    7: (-0.0040338, -0.00022635, -2.3401e-06, -4.1674e-09, -1.0018e-09, 2.3103e-12),
    8: (-4.5211, 0.00014036, -6.8324e-07, -1.7698e-08, 1.9191e-10, 7.0192e-12),
    14: (0.36241, -4.4445e-05, 4.7204e-06, -1.9402e-07, 2.5675e-09, 7.2769e-12),
}  # fmt: skip


def rows(d6, d13, d16, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (28.702, 0.8, 1.883),  # 1
        (9.106, 2.48, None),
        (-70.872, 0.7, 1.74528),
        (29.44, 1.48, None),
        (24.2, 2.03, 1.84666),  # 5
        (-147.188, d6, None),
        (8.362, 2.91, 1.6935),
        (-34.814, 0.2, None),
        (19.036, 2.53, 1.83399),
        (-9.066, 0.89, 1.70632),  # 10
        (5.07, 1.23, None),
        (-39.061, 1.26, 1.48749),
        (-23.988, d13, None),
        (27.246, 2.91, 1.6935),
        (-12.0, 0.8, 1.75),  # 15
        (-29.279, d16, None),
        (INF, 1.0, 1.51633),
        (INF, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7538954B2/table-1")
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
