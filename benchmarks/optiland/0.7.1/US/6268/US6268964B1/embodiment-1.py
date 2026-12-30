"""Zoom lens, 8 elements, 5.28 to 13.5 mm, f/2.8 to 5.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.26  # no value depends on it

POSITIONS = {  # d8, d9, d17, d19
    1: (13.016, 8.99, 5.752, 0.0009498437),
    2: (8.282, 7.698, 7.044, 0.001234771),
    3: (5.607, 6.406, 8.336, 0.001481166),
    4: (4.09, 5.114, 9.628, 0.001519884),
    5: (3.288, 3.822, 10.92, 0.001729265),
    6: (2.959, 2.53, 12.212, 0.001954806),
    7: (2.959, 1.238, 13.504, 0.002195791),
}

ASPHERES = {  # surface: K, A4, A6, A8
    16: (0.0, -0.0007345, -1.27e-05, -2.706e-07),
}  # fmt: skip


def rows(d8, d9, d17, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (23.001, 1.3, 1.83481),  # 1
        (9.519, 3.064, None),
        (-78.783, 2.111, 1.80518),
        (-18.069, 0.5, None),
        (-50.606, 1.1, 1.834),  # 5
        (8.208, 1.724, None),
        (10.277, 2.2, 1.80518),
        (28.368, d8, None),
        (INF, d9, None),
        (8.837, 2.391, 1.6516),  # 10
        (66.089, 0.123, None),
        (10.132, 2.892, 1.58913),
        (-26.075, 0.438, None),
        (-16.474, 1.2, 1.80518),
        (12.656, 1.875, None),  # 15
        (23.608, 1.827, 1.6691),
        (-53.449, d17, None),
        (INF, 5.0, 1.51633),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6268964B1/embodiment-1")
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
table = rows(*POSITIONS[6])
lens = build(table)
out["f_6"] = focal_length(lens)
table = rows(*POSITIONS[7])
lens = build(table)
out["f_7"] = focal_length(lens)
print(json.dumps(out))
