"""Zoom lens, 6 elements, 5.97 to 11.25 mm, f/2.95 to 4.24. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.3  # no value depends on it

POSITIONS = {  # d3, d9, d11, d13
    1: (13.838, 4.313, 1.275, 0.9984745),
    2: (8.614, 7.044, 1.475, 0.9977692),
    3: (6.752, 9.625, 1.275, 0.9968775),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-3.049, -0.0001380355, 8.36832e-06, -4.7182e-07, 9.42658e-08),
    6: (-4.013768, -2.50034e-05, 3.50488e-06, 1.69233e-07, 1.011e-07),
    10: (1.04988, -0.000614654, 1.08191e-05, -3.22999e-07, -1.08181e-07),
    11: (-2.592948, -0.000357413, 1.2156e-05, -8.0012e-07, -6.06779e-08),
}  # fmt: skip


def rows(d3, d9, d11, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (60.066, 2.2, 1.84666),  # 1
        (-34.975, 0.7, 1.7433),
        (8.191, d3, None),
        (INF, 0.6, None),
        (17.874, 1.7, 1.60602),  # 5
        (-13.857, 0.2, None),
        (5.843, 2.65, 1.834),
        (-5.843, 1.0, 1.76182),
        (3.453, d9, None),
        (25.251, 2.25, 1.60602),  # 10
        (-9.601, d11, None),
        (INF, 1.7, 1.5168),
        (INF, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6809878B2/embodiment-2")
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
