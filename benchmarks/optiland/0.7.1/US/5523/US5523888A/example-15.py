"""Zoom lens, 11 elements, 28.44 to 101.5 mm, f/3.12 to 8.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d9, d14, d20
    1: (8.42, 0.5, 9.83, 5.878483),
    2: (5.55, 4.58, 3.75, 24.50834),
    3: (1.73, 6.87, 0.37, 57.17765),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.2761, -9.179e-06, 1.352e-08, -4.895e-10),
    11: (5.796, -7.867e-05, -3.755e-07, -1.085e-08),
    14: (-2.66, -0.0001296, 1.492e-07, -2.596e-09),
}  # fmt: skip


def rows(d5, d9, d14, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (390.93, 3.6, 1.51633),  # 1
        (-27.82, 1.2, 1.804),
        (17.07, 1.26, None),
        (19.22, 3.1, 1.84665),
        (159.84, d5, None),  # 5
        (16.75, 1.0, 1.84665),
        (11.9, 5.0, 1.48749),
        (-20.05, 1.0, 1.84665),
        (-27.05, d9, None),
        (INF, 2.85, None),  # 10
        (-25.72, 2.66, 1.80518),
        (-386.36, 0.42, None),
        (-145.42, 6.35, 1.77249),
        (-13.98, d14, None),
        (-46.54, 2.7, 1.84665),  # 15
        (-21.09, 0.71, None),
        (-21.72, 1.3, 1.69679),
        (317.14, 5.37, None),
        (-16.72, 1.5, 1.77249),
        (-122.43, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5523888A/example-15")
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
