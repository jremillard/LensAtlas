"""Zoom lens, 7 elements, 5.93 to 11.86 mm, f/2.53 to 4.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.3  # no value depends on it

POSITIONS = {  # d6, d12, d16, d18
    1: (6.03, 2.8, 0.5, 0.602217),
    2: (4.35, 1.45, 3.53, 0.595714),
    3: (1.01, 0.45, 7.86, 0.629398),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (-33.9128, -0.00424625, -0.000645997, -3.1598e-05, -9.25428e-06),
    12: (1.53104, -0.000236218, -0.000472887, 8.34842e-05, -1.28464e-05),
    13: (-4707610.0, 0.00440682, -0.000631844, 0.000257699, -2.64686e-05),
    14: (-3933610.0, 0.00667082, -0.000528202, 0.000296821, -2.0824e-05),
}  # fmt: skip


def rows(d6, d12, d16, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (14.85, 0.8, 1.696797),  # 1
        (6.0, 2.5, None),
        (INF, 7.5, 1.696797),
        (INF, 0.2, None),
        (15.414, 1.7, 1.719995),  # 5
        (101.631, d6, None),
        (INF, 0.7, None),
        (8.005, 2.0, 1.729157),
        (-10.983, 0.6, 1.800999),
        (10.278, 0.4, None),  # 10
        (16.834, 1.7, 1.583126),
        (-4.797, d12, None),
        (200.46, 1.5, 1.49171),
        (140.915, 0.5, None),
        (-10.529, 0.7, 1.799516),  # 15
        (9.677, d16, None),
        (INF, 0.6, 1.51633),
        (INF, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7248418B2/example-11")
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
