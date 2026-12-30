"""Projection zoom lens, 11 elements, 1 to 1.6 mm, f/1.7 to 2.08. Optiland 0.7.1.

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
    1: (1.072, 1.158, 0.102, 0.025, -0.0001399766),
    2: (0.556, 0.626, 0.669, 0.499, -0.0003508992),
    3: (0.433, 0.356, 0.871, 0.686, 0.001957251),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-81.0002, 0.18771, -0.1307, 0.091879, -0.023983),
    2: (0.0, 0.16012, -0.16976, 0.13718, -0.056545),
}  # fmt: skip


def rows(d4, d8, d10, d19, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (-10.997, 0.215, 1.491),  # 1
        (INF, 0.427, None),
        (-2.475, 0.077, 1.6584),
        (1.534, d4, None),
        (-31.107, 0.146, 1.8061),  # 5
        (-3.378, 0.005, None),
        (1.824, 0.188, 1.834),
        (9.275, d8, None),
        (1.862, 0.168, 1.4875),
        (-18.007, d10, None),  # 10
        (-2.205, 0.051, 1.8467),
        (1.72, 0.064, None),
        (-6.473, 0.131, 1.8),
        (-1.328, 0.054, None),
        (-0.833, 0.077, 1.8052),  # 15
        (2.356, 0.324, 1.6204),
        (-1.243, 0.071, None),
        (7.37, 0.301, 1.7174),
        (-1.76, d19, None),
        (3.35, 0.242, 1.6031),  # 20
        (-4.885, 0.624, None),
        (INF, 1.344, 1.5163),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8270092B2/example-12")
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
