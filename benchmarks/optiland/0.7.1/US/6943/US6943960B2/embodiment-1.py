"""Zoom lens, 6 elements, 5.8 to 15.96 mm, f/2.9 to 5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.29  # no value depends on it

POSITIONS = {  # d4, d10, d14
    1: (14.56, 5.28, 0.01460611),
    2: (7.24, 9.4, 0.008981044),
    3: (2.84, 16.19, 0.01508692),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (-4.9999935, 0.0033683977, -0.00019741958, -1.4767677e-05, -1.6776015e-07),
    10: (-0.8907525, 0.0036796439, 3.3159871e-05, -1.8135579e-05, -1.4023255e-07),
}  # fmt: skip


def rows(d4, d10, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (289.1745, 1.0, 1.80348),  # 1
        (5.649, 2.16, None),
        (8.143, 1.83, 1.92286),
        (13.5774, d4, None),
        (INF, 0.4, None),  # 5
        (5.572, 3.54, 1.713),
        (-5.572, 0.56, 1.6668),
        (7.1924, 0.15, None),
        (5.7845, 1.05, 1.56865),
        (7.6893, d10, None),  # 10
        (24.9237, 1.81, 1.48749),
        (-24.9237, 4.05, None),
        (INF, 0.91, 1.5168),
        (INF, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6943960B2/embodiment-1")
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
