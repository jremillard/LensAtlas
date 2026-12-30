"""Zoom lens, 9 elements, 7.13 to 20.74 mm, f/2.06 to 2.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.36  # no value depends on it

POSITIONS = {  # d2, d8, d16, d19, d21
    1: (0.6, 24.27, 5.76, 1.57, 2.002865),
    2: (2.14, 19.98, 5.93, 2.0, 1.996373),
    3: (7.6, 10.06, 6.76, 3.32, 2.00989),
    4: (14.65, 1.7, 9.38, 4.96, 2.004967),
    5: (16.18, 1.84, 9.92, 4.67, 2.004185),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (0.43134, -0.00024855, -8.0173e-06, 2.4656e-07, -8.5528e-09),
    17: (1.3914, -6.8845e-05, 2.435e-07, -1.3222e-08, 1.6634e-10),
}  # fmt: skip


def rows(d2, d8, d16, d19, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (35.215, 3.7, 1.51633),  # 1
        (INF, d2, None),
        (43.552, 1.1, 1.7495),
        (11.329, 4.47, None),
        (-93.546, 1.0, 1.6935),  # 5
        (13.702, 1.61, None),
        (15.92, 2.7, 1.84666),
        (61.68, d8, None),
        (INF, 0.9, None),
        (INF, 1.4, None),  # 10
        (9.378, 3.5, 1.883),
        (209.089, 0.2, None),
        (11.069, 2.15, 1.7433),
        (-21.135, 0.5, 1.84666),
        (5.994, 1.2, None),  # 15
        (INF, d16, None),
        (16.383, 2.1, 1.8061),
        (-41.934, 0.8, 1.58144),
        (INF, d19, None),
        (INF, 3.39, 1.51633),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6633437B1/example-1")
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
print(json.dumps(out))
