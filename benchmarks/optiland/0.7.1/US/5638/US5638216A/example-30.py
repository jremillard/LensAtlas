"""Zoom lens, 10 elements, 1 to 7.88 mm, f/1.85 to 2.83. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d11, d14, d18, d22
    1: (0.13, 2.36, 0.69, 0.37, 0.396544),
    2: (1.46, 1.03, 0.34, 0.71, 0.403577),
    3: (2.25, 0.24, 0.69, 0.37, 0.390454),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (-0.247719, -0.0229792, -0.0104836, -0.00204795, 0.00312741),
    17: (-0.260827, -0.00185863, 0.0322762, 0.0634142, -0.00795425),
    18: (-5.69574, -0.0201185, 0.00817666, 0.0561454, -0.12143),
}  # fmt: skip


def rows(d5, d11, d14, d18, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (7.8938, 0.1571, 1.84666),  # 1
        (3.361, 0.6632, 1.60311),
        (-19.4128, 0.0349, None),
        (2.6594, 0.4188, 1.7725),
        (7.0372, d5, None),  # 5
        (7.6805, 0.0873, 1.7725),
        (0.9721, 0.3619, None),
        (-2.0784, 0.0873, 1.6968),
        (1.508, 0.2063, None),
        (1.9801, 0.2967, 1.84666),  # 10
        (9.8576, d11, None),
        (INF, 0.19, None),
        (1.55395, 0.5759, 1.58313),
        (-103.1418, d14, None),
        (1.9131, 0.1047, 1.84666),  # 15
        (1.0111, 0.0279, None),
        (1.07126, 0.7417, 1.58313),
        (-2.46575, d18, None),
        (-3.6422, 0.1047, 1.834),
        (30.0019, 0.5236, None),  # 20
        (INF, 0.925, 1.51633),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5638216A/example-30")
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
