"""Zoom lens, embodiment 1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d11, d19, d24
    1: (0.21, 5.6, 2.17, 1.210736),
    2: (4.36, 1.45, 0.95, 2.425483),
    3: (5.53, 0.28, 2.17, 1.20351),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (-3.28284, 0.00112399, -0.000624228, 0.000422206, -5.08736e-05),
    22: (24.3818, 0.0104644, 0.00224937, 0.000153363, 0.0),
}  # fmt: skip


def rows(d5, d11, d19, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (10.64, 0.31, 1.84666),  # 1
        (5.831, 1.2, 1.603112),
        (-544.722, 0.05, None),
        (5.611, 0.75, 1.696797),
        (15.848, d5, None),  # 5
        (12.0, 0.14, 1.772499),
        (1.259, 0.59, None),
        (-3.16, 0.14, 1.696797),
        (3.752, 0.18, None),
        (2.989, 0.38, 1.84666),  # 10
        (23.084, d11, None),
        (INF, 0.26, None),
        (4.792, 0.99, 1.583126),
        (-2.281, 0.14, 1.834),
        (-4.261, 0.12, None),  # 15
        (INF, 0.19, 1.523),
        (INF, 0.71, 1.4165),
        (INF, 0.19, 1.523),
        (INF, d19, None),
        (2.917, 0.14, 1.805181),  # 20
        (1.626, 0.81, 1.583126),
        (-7.491, 0.71, None),
        (INF, 0.82, 1.51633),
        (INF, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5771123A/embodiment-1")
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
