"""Projection lens with variable focal length, 8 elements, 1 to 1.1 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d18
    1: (1.116, 0.139, 0.000645361),
    2: (0.955, 0.222, -0.0008474497),
    3: (0.857, 0.277, -0.001426915),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    3: (0.0, 0.0134019, -0.141664, 0.177179, -0.252041, -0.110171, 0.157399, 0.201277, -0.00572984, -0.318941, -0.431501, -0.111313, 0.610592, 1.0407, -1.19678),
}  # fmt: skip


def rows(d5, d10, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (2.921, 0.09, 1.4875),  # 1
        (1.128, 0.008, 1.5277),
        (0.98, 0.35, None),
        (3.579, 0.064, 1.4875),
        (1.205, d5, None),  # 5
        (2.139, 0.245, 1.804),
        (-12.525, 0.886, None),
        (INF, 0.941, None),
        (4.933, 0.118, 1.788),
        (-2.301, d10, None),  # 10
        (-0.993, 0.057, 1.8052),
        (2.471, 0.216, None),
        (7.834, 0.39, 1.713),
        (-1.18, 0.168, None),
        (2.143, 0.218, 1.713),  # 15
        (-61.078, 0.554, None),
        (INF, 1.266, 1.5163),
        (INF, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8116010B2/example-6")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
