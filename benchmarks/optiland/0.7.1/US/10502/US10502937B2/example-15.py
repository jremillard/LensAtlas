"""Zoom lens, 14 elements, 4.25 to 62.41 mm, f/1.63 to 3.58. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.21  # no value depends on it

POSITIONS = {  # d5, d12, d13, d18, d20
    1: (0.6, 41.65, 12.89, 2.33, 6.78),
    2: (23.92, 18.33, 3.4, 6.23, 12.37),
    3: (40.98, 1.27, 1.2, 11.51, 9.29),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (0.0, 7.00154e-05, -9.56717e-07, 2.23446e-08, -2.19934e-10, 5.58216e-13),
    9: (0.0, 2.03014e-05, -1.73413e-06, 4.54113e-08, -5.93032e-10, 2.50946e-12),
    14: (0.0, -1.4278e-05, 1.4891e-08, 0.0, 0.0, 0.0),
    15: (0.0, 3.2134e-05, 1.87989e-08, 0.0, 0.0, 0.0),
    19: (0.0, 8.28574e-05, -6.70538e-07, 0.0, 0.0, 0.0),
    20: (0.0, 2.72604e-05, -6.70538e-07, 0.0, 0.0, 0.0),
    21: (0.0, 3.43371e-05, -6.70538e-07, 0.0, 0.0, 0.0),
    22: (0.0, 0.000210868, -1.28308e-06, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d12, d13, d18, d20):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (74.305, 1.6, 2.001),  # 1
        (39.739, 9.8, 1.51633),
        (510.162, 0.25, None),
        (43.101, 6.7, 1.72916),
        (279.799, d5, None),  # 5
        (292.375, 1.0, 1.8515),
        (10.139, 6.5, None),
        (-35.627, 0.8, 1.63493),
        (24.038, 2.79, None),
        (-50.917, 1.0, 1.58313),  # 10
        (23.297, 4.0, 2.00069),
        (-54.268, d12, None),
        (INF, d13, None),
        (16.043, 5.7, 1.8322),
        (-120.926, 1.87, None),  # 15
        (25.968, 1.0, 1.85478),
        (8.834, 4.4, 1.43875),
        (-37.9, d18, None),
        (-25.596, 1.0, 1.53071),
        (14.29, d20, None),  # 20
        (13.514, 4.3, 1.53071),
        (-44.164, 0.45, None),
        (66.275, 1.0, 1.85478),
        (9.67, 5.0, 1.7725),
        (-26.17, 1.9, None),  # 25
        (INF, 1.66, 1.51633),
        (INF, 1.1, None),
        (INF, 0.5, 1.51633),
        (INF, 0.4, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10502937B2/example-15")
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
