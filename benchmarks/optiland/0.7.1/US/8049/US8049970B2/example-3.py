"""Zoom lens, 8 elements, 6.61 to 31.69 mm, f/3.74 to 5.76. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.33  # no value depends on it

POSITIONS = {  # d4, d8, d14, d16
    1: (1.15, 11.78, 5.01, 3.35),
    2: (7.09, 6.32, 10.35, 2.88),
    3: (13.79, 1.55, 13.81, 3.31),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.089, 0.00069913, -2.66634e-05, 5.4819e-07, -4.25249e-09),
    6: (-0.296, 0.00017988, 1.54509e-05, -3.56752e-06, 7.97263e-08),
    10: (-0.166, -0.00042981, 2.9259e-05, 4.3526e-06, 4.57241e-07),
    11: (0.0, 0.00101731, 2.95209e-05, 1.04258e-05, 3.52701e-07),
    15: (-1.49, 5.63156e-05, -7.43659e-06, 7.17793e-07, -1.89625e-08),
}  # fmt: skip


def rows(d4, d8, d14, d16):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (18.267, 0.8, 1.84666),  # 1
        (12.871, 0.32, None),
        (13.474, 2.99, 1.6968),
        (200.326, d4, None),
        (-25.331, 1.0, 1.80495),  # 5
        (4.706, 1.64, None),
        (8.093, 2.16, 1.92286),
        (17.2, d8, None),
        (INF, 0.1, None),
        (5.328, 2.14, 1.58313),  # 10
        (-12.904, 0.1, None),
        (13.257, 1.41, 1.6968),
        (-13.257, 0.8, 1.68893),
        (4.281, d14, None),
        (15.208, 2.26, 1.52542),  # 15
        (-29.575, d16, None),
        (INF, 0.5, 1.54771),
        (INF, 0.5, None),
        (INF, 0.5, 1.51633),
        (INF, 0.49, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8049970B2/example-3")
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
