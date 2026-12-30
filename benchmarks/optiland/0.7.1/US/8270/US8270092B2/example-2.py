"""Projection zoom lens, 11 elements, 1 to 1.6 mm, f/1.71 to 2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d4, d8, d10, d19, d23
    1: (1.377, 1.48, 0.124, 0.026, -0.001874918),
    2: (0.747, 0.97, 0.75, 0.535, -0.003044793),
    3: (0.597, 0.684, 0.974, 0.744, -0.001383198),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-81.0018, 0.10354, -0.041499, 0.016873, -0.0022482),
    2: (-72.981, 0.082281, -0.054829, 0.020869, -0.0049802),
}  # fmt: skip


def rows(d4, d8, d10, d19, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (206.667, 0.229, 1.491),  # 1
        (12.152, 0.513, None),
        (-3.399, 0.082, 1.713),
        (1.644, d4, None),
        (-29.727, 0.169, 1.834),  # 5
        (-3.959, 0.005, None),
        (2.063, 0.226, 1.7995),
        (9.097, d8, None),
        (2.114, 0.179, 1.5163),
        (-16.961, d10, None),  # 10
        (-2.687, 0.055, 1.8052),
        (1.843, 0.06, None),
        (-18.427, 0.146, 1.6385),
        (-1.517, 0.071, None),
        (-0.853, 0.082, 1.8052),  # 15
        (2.726, 0.376, 1.6516),
        (-1.31, 0.034, None),
        (10.292, 0.296, 1.8052),
        (-2.08, d19, None),
        (3.624, 0.262, 1.6031),  # 20
        (-5.013, 0.666, None),
        (INF, 1.436, 1.5163),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8270092B2/example-2")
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
