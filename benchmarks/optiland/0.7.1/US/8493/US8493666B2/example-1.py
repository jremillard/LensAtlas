"""Zoom lens, 13 elements, 3.61 to 147 mm, f/2.44 to 5.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.18  # no value depends on it

POSITIONS = {  # d5, d11, d12, d20, d22, d25
    1: (0.5, 28.1, 14.64, 1.79, 3.94, 7.77),
    2: (18.88, 10.78, 1.53, 5.13, 5.39, 15.2),
    3: (72.12, 0.99, 2.04, 18.0, 17.68, 7.68),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (36.816, 1.51224e-05, -1.40667e-08, -3.11437e-12, 0.0),
    7: (0.00280854, -5.61496e-07, -3.71099e-07, 3.93714e-10, 0.0),
    13: (-0.308184, -6.13413e-05, -1.82144e-07, -8.15076e-09, 2.62605e-10),
    14: (0.199608, 3.91461e-05, -1.66528e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d12, d20, d22, d25):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (145.336, 1.2, 1.8061),  # 1
        (56.017, 6.4, 1.59282),
        (-363.559, 0.18, None),
        (47.435, 3.1, 1.59282),
        (108.741, d5, None),  # 5
        (135.649, 0.7, 1.883),
        (8.307, 6.08, None),
        (-32.885, 0.7, 1.7725),
        (27.488, 0.2, None),
        (18.026, 1.9, 1.92286),  # 10
        (121.04, d11, None),
        (INF, d12, None),
        (9.867, 3.9, 1.55332),
        (-61.033, 1.04, None),
        (45.528, 0.6, 1.64769),  # 15
        (10.04, 0.34, None),
        (13.322, 0.7, 1.804),
        (8.552, 2.55, 1.48749),
        (-25.961, 0.3, None),
        (INF, d20, None),  # 20
        (49.5, 0.7, 1.48749),
        (16.154, d22, None),
        (18.82, 2.65, 1.7859),
        (-31.873, 0.6, 1.94595),
        (-356.488, d25, None),  # 25
        (INF, 0.8, 1.51633),
        (INF, 1.0, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8493666B2/example-1")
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
