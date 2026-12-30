"""Zoom lens, 14 elements, 4.92 to 104.23 mm, f/2.78 to 5.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.25  # no value depends on it

POSITIONS = {  # d5, d13, d21, d25, d29
    1: (0.8, 34.11, 6.73, 6.6, 0.936478),
    2: (28.38, 4.7, 11.35, 16.19, 0.922614),
    3: (40.09, 1.77, 40.77, 4.13, 0.928826),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (0.0257794, -5.66906e-05, -5.3736e-07, 9.71222e-09, -4.12277e-10),
    23: (-0.528143, -5.34071e-06, 8.56601e-07, -3.33911e-08, 4.98653e-10),
}  # fmt: skip


def rows(d5, d13, d21, d25, d29):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (74.324, 1.93, 1.8061),  # 1
        (36.134, 6.1, 1.496999),
        (-1593.867, 0.1, None),
        (34.292, 4.37, 1.603112),
        (132.338, d5, None),  # 5
        (55.422, 1.02, 1.882997),
        (8.94, 3.73, None),
        (45.883, 0.87, 1.882997),
        (16.672, 2.94, None),
        (-57.628, 0.76, 1.882997),  # 10
        (45.188, 0.1, None),
        (20.109, 2.37, 1.92286),
        (-1004.281, d13, None),
        (INF, 1.4, None),
        (10.269, 3.41, 1.743198),  # 15
        (32.248, 1.48, None),
        (16.211, 1.07, 1.8061),
        (9.495, 0.29, None),
        (15.959, 0.61, 2.0033),
        (7.149, 2.09, 1.693501),  # 20
        (-107.309, d21, None),
        (INF, 0.0, None),
        (23.667, 2.14, 1.743198),
        (-23.155, 0.51, 1.761821),
        (-943.315, d25, None),  # 25
        (200.0, 1.2, 1.51633),
        (INF, 1.5, None),
        (INF, 0.76, 1.51633),
        (INF, d29, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7692871B2/example-6")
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
