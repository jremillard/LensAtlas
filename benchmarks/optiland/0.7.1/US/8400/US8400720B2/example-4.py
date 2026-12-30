"""Projection zoom lens, 15 elements, 34.01 to 57.95 mm, f/1.99 to 2.81. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d11, d14, d17, d25, d31
    1: (34.44, 20.34, 5.72, 1.5, 1.0, 7.227256),
    2: (13.83, 14.56, 8.35, 6.59, 19.67, 6.93711),
    3: (3.61, 2.5, 7.55, 18.37, 30.97, 6.591262),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, -3.983e-06, 6.051e-09, -3.078e-12, -4.763e-14, 2.063e-17),
    4: (0.0, -1.086e-05, -9.85e-10, 5.575e-13, -1.046e-13, 7.12e-17),
}  # fmt: skip


def rows(d9, d11, d14, d17, d25, d31):
    """Surfaces 1 to 31: radius, thickness, index."""
    return [
        (31.76, 7.0, 1.8052),  # 1
        (21.5, 8.89, None),
        (111.35, 2.5, 1.5831),
        (35.27, 8.75, None),
        (-35.12, 1.8, 1.4875),  # 5
        (936.16, 3.31, 1.8052),
        (-89.45, 3.02, None),
        (-225.94, 2.95, 1.7292),
        (-74.01, d9, None),
        (50.3, 5.19, 1.4875),  # 10
        (-1793.52, d11, None),
        (52.82, 3.13, 1.8467),
        (166.6, 5.0, None),
        (INF, d14, None),
        (8307.24, 1.5, 1.6989),  # 15
        (26.14, 5.45, 1.5163),
        (-175.54, d17, None),
        (36.23, 4.91, 1.5163),
        (-66.13, 2.3, 1.6727),
        (29.41, 6.99, None),  # 20
        (-20.5, 1.35, 1.7205),
        (88.73, 8.33, 1.4875),
        (-26.51, 0.5, None),
        (136.75, 8.06, 1.497),
        (-38.52, d25, None),  # 25
        (82.52, 4.57, 1.8081),
        (-328.51, 1.5, None),
        (INF, 31.74, 1.5163),
        (INF, 7.5, 1.5163),
        (INF, 19.5, 1.8052),  # 30
        (INF, d31, None),  # 31
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8400720B2/example-4")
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
