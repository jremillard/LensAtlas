"""Zoom lens, 10 elements, 36 to 101.999 mm, f/2.57 to 5.83. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d18
    1: (21.469, 7.09713),
    2: (8.502, 17.0177),
    3: (0.8, 33.71406),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (-0.522658, -7.7355e-06, -2.70623e-08, -5.88723e-11, 2.17269e-14),
    17: (-0.285776, 7.43424e-06, 9.05181e-08, -5.57416e-10, 3.12948e-12),
}  # fmt: skip


def rows(d4, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (-61.418, 1.0, 1.835),  # 1
        (33.751, 1.016, None),
        (35.79, 3.918, 1.84666),
        (183.457, d4, None),
        (22.336, 7.558, 1.58144),  # 5
        (-46.965, 0.8, 1.816),
        (-103.565, 0.1, None),
        (25.009, 6.61, 1.58215),
        (-573.108, 0.59, None),
        (-74.148, 1.0, 1.84666),  # 10
        (17.355, 3.984, 1.497),
        (-50.013, 1.083, None),
        (INF, 12.848, None),
        (150.426, 7.784, 1.80518),
        (-12.741, 1.0, 1.883),  # 15
        (-120.777, 5.285, None),
        (-14.088, 1.0, 1.741),
        (-49.932, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5182673A/embodiment-25")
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
