"""Zoom lens, 11 elements, 6.46 to 31 mm, f/3.55 to 5.51. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.32  # no value depends on it

POSITIONS = {  # d6, d11, d14, d19, d23
    1: (1.0, 13.94, 7.74, 6.51, 2.1),
    2: (8.11, 6.83, 3.68, 9.87, 2.8),
    3: (13.94, 1.0, 1.0, 14.55, 0.8),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (2.4, 4.59578e-05, -9.81088e-08, 1.00772e-08, -2.64529e-10),
    8: (-1.216, -0.000292326, 1.91909e-06, 8.81161e-09, 5.50564e-10),
    15: (-1.891, 0.000153592, -1.45143e-06, -2.59228e-08, -1.57617e-08),
    16: (0.0, 0.000235911, -1.82835e-06, -1.45114e-07, -1.35956e-08),
}  # fmt: skip


def rows(d6, d11, d14, d19, d23):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (74.286, 1.2, 1.84666),  # 1
        (16.623, 1.8, None),
        (INF, 10.4, 1.834),
        (INF, 0.1, None),
        (41.599, 2.96, 1.72916),  # 5
        (-16.304, d6, None),
        (-15.059, 1.0, 1.8061),
        (6.734, 1.03, None),
        (18.973, 1.09, 1.497),
        (15.343, 1.63, 1.84666),  # 10
        (-68.348, d11, None),
        (INF, 0.94, None),
        (13.909, 1.07, 1.84666),
        (17.903, d14, None),
        (7.64, 3.15, 1.48749),  # 15
        (-13.821, 1.3, None),
        (17.122, 1.72, 1.72916),
        (-108.235, 1.83, 1.80518),
        (5.564, d19, None),
        (11.442, 0.81, 1.62004),  # 20
        (7.159, 0.56, None),
        (12.564, 2.81, 1.497),
        (-10.291, d23, None),
        (INF, 0.76, 1.54771),
        (INF, 0.55, None),  # 25
        (INF, 0.5, 1.51633),
        (INF, 1.0, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7154680B2/example-2")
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
