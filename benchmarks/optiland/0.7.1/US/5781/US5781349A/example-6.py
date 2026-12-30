"""Zoom lens, 15 elements, 107.98 to 161.97 mm, f/3.6 to 4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d14, d31
    1: (27.57, 192.223393),
    2: (12.72, 225.161165),
    3: (2.83, 258.060075),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.7311, 1.539e-07, 3.127e-11, 2.531e-14, -2.369e-17, 1.169e-20),
    31: (-0.5454, 6.294e-07, 1.65e-10, -1.052e-13, 8.892e-17, -2.415e-20),
}  # fmt: skip


def rows(d14, d31):
    """Surfaces 1 to 31: radius, thickness, index."""
    return [
        (64.45, 5.0, 1.60311),  # 1
        (45.98, 5.56, None),
        (52.55, 5.84, 1.51633),
        (68.69, 2.99, None),
        (96.15, 3.5, 1.60311),  # 5
        (47.69, 11.78, None),
        (50.2, 8.0, 1.51633),
        (169.18, 4.28, None),
        (-335.38, 2.0, 1.60311),
        (134.11, 26.27, None),  # 10
        (-43.63, 2.0, 1.60311),
        (145.86, 1.94, None),
        (200.15, 6.68, 1.834),
        (-118.67, d14, None),
        (INF, 0.54, None),  # 15
        (342.95, 4.7, 1.51633),
        (-166.09, 5.76, None),
        (-58.8, 2.5, 1.7725),
        (-82.9, 0.12, None),
        (77.27, 10.76, 1.51633),  # 20
        (-117.3, 17.65, None),
        (-119.91, 2.33, 1.7859),
        (135.29, 3.13, None),
        (306.18, 7.63, 1.48749),
        (-76.2, 3.46, None),  # 25
        (-59.14, 2.8, 1.8061),
        (-211.59, 0.2, None),
        (2391.07, 7.89, 1.48749),
        (-69.64, 0.2, None),
        (342.89, 6.5, 1.48749),  # 30
        (-110.0, d31, None),  # 31
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5781349A/example-6")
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
