"""Zoom lens, 7 elements, 5.8 to 16.24 mm, f/2.84 to 4.93. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.29  # no value depends on it

POSITIONS = {  # d6, d12, d16
    1: (15.432, 4.358, 2.514007),
    2: (6.06, 8.885, 2.513769),
    3: (1.876, 14.543, 2.513778),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (-2.8821, -6.8466e-05, -2.6229e-05, 3.0039e-06, -1.7573e-07),
    13: (74.3961, -0.00072331, -1.9771e-05, -1.0473e-06, 2.4613e-08),
}  # fmt: skip


def rows(d6, d12, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (26.083, 1.0, 1.8044),  # 1
        (9.8417, 1.8042, None),
        (1857.5031, 1.0, 1.51823),
        (8.5385, 1.1676, None),
        (9.789, 2.0846, 1.80518),  # 5
        (20.6297, d6, None),
        (INF, 0.4, None),
        (11.2714, 1.63, 1.58313),
        (-22.6904, 0.1, None),
        (7.6838, 2.218, 1.788),  # 10
        (-7.0146, 1.666, 1.6727),
        (3.929, d12, None),
        (109.4427, 2.3, 1.58313),
        (-8.9226, 0.1, None),
        (INF, 2.17, 1.5168),  # 15
        (INF, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6833964B2/example-3")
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
