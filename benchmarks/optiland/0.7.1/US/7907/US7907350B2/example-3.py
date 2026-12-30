"""Zoom lens, 13 elements, 6.5 to 30.6 mm, f/3.65 to 5.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.33  # no value depends on it

POSITIONS = {  # d8, d13, d19, d22, d27
    1: (1.1945, 11.4032, 6.9585, 3.2125, 1.000229),
    2: (6.9917, 5.6059, 2.1658, 8.0052, 1.000391),
    3: (11.4976, 1.1001, 2.7858, 7.3851, 0.999997),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0329, 3.479e-05, 2.2566e-07, -2.1282e-09, 6.3103e-11),
    10: (1.5562, -0.0004979, 6.3851e-06, -1.5965e-06, 6.4407e-08),
    16: (-1.8998, 0.00010827, -1.4249e-06, -1.4781e-07, 4.36e-09),
    22: (0.0, 0.00011216, 3.8228e-06, -4.4883e-07, 1.4098e-08),
}  # fmt: skip


def rows(d8, d13, d19, d22, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (50.0, 1.0, 1.84666),  # 1
        (10.6981, 2.1, None),
        (INF, 10.5, 1.804),
        (INF, 0.2, None),
        (63.4799, 1.8, 1.816),  # 5
        (-45.5382, 0.1, None),
        (20.036, 2.6, 1.49782),
        (-16.4521, d8, None),
        (-22.2518, 0.9, 1.816),
        (9.0739, 1.0, None),  # 10
        (-10.4412, 0.9, 1.816),
        (9.376, 1.8, 1.84666),
        (-25.5289, d13, None),
        (INF, 0.2, None),
        (8.449, 2.2, 1.589129),  # 15
        (-20.8665, 0.1, None),
        (8.1025, 3.4, 1.49782),
        (-6.497, 0.9, 1.743997),
        (6.6331, d19, None),
        (10.6344, 0.9, 1.720467),  # 20
        (7.1416, 2.6, 1.49782),
        (-19.211, d22, None),
        (-69.2138, 3.5, 1.51633),
        (-6.0271, 0.9, 1.755199),
        (-23.9599, 3.3195, None),  # 25
        (INF, 1.65, 1.54437),
        (INF, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7907350B2/example-3")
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
