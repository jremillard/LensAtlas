"""Zoom lens, 14 elements, 20.5 to 34 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d11, d13, d17, d26
    1: (19.81245, 3.53277, 1.3, 9.12737, 38.521107),
    2: (13.19465, 8.03935, 3.06781, 6.88872, 41.103152),
    3: (7.5454, 10.95058, 5.05089, 4.40569, 44.341121),
    4: (1.0, 12.18067, 6.45949, 2.0, 50.653516),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 3.9665e-06, 7.7825e-09, -1.3483e-11, 2.1699e-14),
}  # fmt: skip


def rows(d8, d11, d13, d17, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (42.2348, 2.5, 1.77279),  # 1
        (18.6087, 12.6784, None),
        (-85.0463, 2.0, 1.78797),
        (42.8849, 3.4377, None),
        (-281.6993, 2.8294, 1.75692),  # 5
        (-91.5606, 0.2, None),
        (37.8425, 3.5687, 1.75692),
        (79.7702, d8, None),
        (49.3392, 1.2, 1.71736),
        (25.1981, 8.9627, 1.5186),  # 10
        (-57.2394, d11, None),
        (38.8324, 2.9313, 1.713),
        (141.4542, d13, None),
        (INF, 2.0, None),
        (-45.2367, 1.2, 1.7481),  # 15
        (25.3136, 3.2146, 1.80518),
        (86.3355, d17, None),
        (49.6845, 3.788, 1.65844),
        (-66.2974, 1.5, None),
        (52.9095, 2.0, 1.7847),  # 20
        (26.853, 1.9865, None),
        (134.4554, 2.8736, 1.79668),
        (-107.7591, 0.2, None),
        (540.8718, 5.9855, 1.6228),
        (-19.9107, 1.7, 1.86074),  # 25
        (-49.3725, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5668668A/embodiment-2")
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
print(json.dumps(out))
