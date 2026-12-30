"""Zoom lens, 10 elements, 6.307 to 18.907 mm, f/3.5 to 3.91. Optiland 0.7.1.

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

POSITIONS = {  # d6, d11, d16, d19, d23
    1: (0.9, 8.381, 6.055, 5.543, 0.5302348),
    2: (4.163, 5.118, 3.112, 8.486, 0.5190005),
    3: (8.059, 1.222, 1.145, 10.453, 0.5284367),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 8.0485e-05, -2.2188e-07, 1.9223e-09, -6.1379e-11),
    16: (0.0, 0.0014999, 4.0636e-05, 2.6461e-06, 2.8612e-08),
    21: (0.0, 0.00021538, 7.6744e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d11, d16, d19, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (23.612, 0.8, 1.84666),  # 1
        (10.565, 2.6, None),
        (INF, 9.0, 1.84666),
        (INF, 0.1, None),
        (14.525, 2.1, 1.6935),  # 5
        (-20.733, d6, None),
        (-34.71, 0.8, 1.883),
        (7.431, 1.25, None),
        (-11.985, 0.8, 1.5168),
        (7.833, 1.4, 1.84666),  # 10
        (67.126, d11, None),
        (INF, 0.12, None),
        (5.734, 2.1, 1.62299),
        (-49.673, 0.5, None),
        (159.819, 0.7, 1.584),  # 15
        (9.845, d16, None),
        (12.138, 0.7, 1.84666),
        (5.778, 2.0, 1.58913),
        (-42.491, d19, None),
        (10.132, 1.7, 1.53048),  # 20
        (15.083, 3.3, None),
        (INF, 1.0, 1.5168),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7113346B1/example")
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
