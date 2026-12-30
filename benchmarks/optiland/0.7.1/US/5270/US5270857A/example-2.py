"""Zoom lens, 11 elements, 36 to 77.4 mm, f/3.5 to 6.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d17, d23
    1: (22.81, 5.66, 22.07058),
    2: (8.51, 2.26, 41.753606),
    3: (0.81, 3.19, 49.563274),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, -9.349e-06, -6.576e-09, -6.939e-11),
    19: (0.0, -4.621e-05, 3.168e-07, -8.952e-09),
}  # fmt: skip


def rows(d6, d17, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (74.86, 2.0, 1.6968),  # 1
        (29.93, 3.84, None),
        (246.17, 1.8, 1.59204),
        (23.34, 2.27, None),
        (20.07, 3.3, 1.76272),  # 5
        (36.86, d6, None),
        (23.19, 2.3, 1.6968),
        (182.54, 0.15, None),
        (22.5, 2.2, 1.73633),
        (68.62, 0.15, None),  # 10
        (25.21, 2.0, 1.77347),
        (72.32, 0.88, None),
        (-60.51, 2.4, 1.81292),
        (14.39, 1.82, None),
        (791.02, 2.5, 1.68691),  # 15
        (-21.56, 1.2, None),
        (INF, d17, None),
        (-70.71, 3.0, 1.5609),
        (-14.67, 1.5, None),
        (-11.68, 0.8, 1.883),  # 20
        (104.31, 0.06, None),
        (111.65, 3.0, 1.58347),
        (-24.38, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5270857A/example-2")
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
