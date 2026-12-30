"""Zoom lens for video cameras, 11 elements, 3.7 to 83.21 mm, f/1.65 to 3.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.19  # no value depends on it

POSITIONS = {  # d5, d13, d18, d24
    1: (0.7, 20.36, 10.17, 3.087861),
    2: (12.02, 9.04, 5.15, 8.107461),
    3: (19.26, 1.8, 11.66, 1.604796),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (-4.14531, 0.000792437, -1.70529e-05, 3.2352e-07, 2.9557e-09),
    16: (-20.7521, 0.000171238, -8.68267e-06, 3.41507e-07, 2.96413e-09),
}  # fmt: skip


def rows(d5, d13, d18, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (41.972, 1.1, 1.84666),  # 1
        (20.411, 4.5, 1.696797),
        (593.259, 0.15, None),
        (20.927, 2.5, 1.772499),
        (51.789, d5, None),  # 5
        (19.005, 0.7, 1.882997),
        (4.966, 2.82, None),
        (-14.156, 0.6, 1.834807),
        (31.325, 0.04, None),
        (8.379, 2.6, 1.84666),  # 10
        (-19.128, 0.31, None),
        (-9.376, 0.6, 1.804),
        (20.005, d13, None),
        (INF, 0.7, None),
        (8.451, 3.65, 1.583126),  # 15
        (-23.424, 0.15, None),
        (11.097, 0.7, 1.84666),
        (7.069, d18, None),
        (12.62, 3.0, 1.51633),
        (-7.111, 0.6, 1.805181),  # 20
        (-12.389, 2.71, None),
        (INF, 4.0, 1.51633),
        (INF, 0.0, None),
        (INF, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6476977B1/example-1")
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
