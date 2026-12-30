"""Zoom lens, 14 elements, 28.84 to 72.75 mm, f/4.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d12, d22, d25, d27
    1: (1.0, 15.059, 6.419, 7.198, 26.058),
    2: (15.544, 6.673, 5.821, 7.795, 33.214),
    3: (27.008, 1.5, 2.0, 11.616, 47.652),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 9.5054e-06, -3.4642e-08, 7.7612e-11, -1.6574e-13),
    11: (0.0, 6.7288e-06, 5.4614e-08, -3.6404e-10, 2.3257e-12),
    13: (0.0, -2.1186e-05, -7.3634e-08, 1.6904e-09, -1.1643e-11),
    14: (0.0, -1.7597e-05, -5.0603e-08, 1.3252e-09, -9.7048e-12),
    21: (0.0, -2.9294e-05, 8.1602e-08, -5.0867e-10, 1.0618e-12),
    22: (0.0, 1.7459e-05, 1.18e-08, -5.7438e-11, -3.0424e-13),
    25: (0.0, -2.9057e-06, 1.1449e-08, 1.9896e-10, -1.0878e-12),
}  # fmt: skip


def rows(d3, d12, d22, d25, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (42.299, 1.8, 1.85505),  # 1
        (34.36, 9.499, 1.59489),
        (157.374, d3, None),
        (70.751, 0.08, 1.5529),
        (57.333, 1.2, 1.7469),  # 5
        (12.936, 7.115, None),
        (-110.542, 0.9, 1.80932),
        (68.057, 0.5, None),
        (33.413, 3.284, 1.85505),
        (-86.602, 1.082, None),  # 10
        (-31.26, 0.9, 1.81081),
        (-74.085, d12, None),
        (190.058, 2.413, 1.59412),
        (-37.646, 2.5, None),
        (INF, 1.5, None),  # 15
        (17.031, 3.065, 1.59489),
        (23.462, 4.305, None),
        (-41.951, 0.8, 1.91048),
        (20.801, 2.916, 1.56605),
        (2967.397, 1.708, None),  # 20
        (30.335, 5.837, 1.6998),
        (-20.841, d22, None),
        (251.633, 1.362, 1.65222),
        (-748.375, 0.7, 1.59412),
        (28.341, d25, None),  # 25
        (INF, 0.8, 1.51872),
        (INF, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9086562B2/example-4")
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
