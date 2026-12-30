"""Zoom lens, 9 elements, 1.975 to 5.703 mm, f/2.32 to 4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.099  # no value depends on it

POSITIONS = {  # d8, d16, d18
    1: (8.58, 0.23, 1.961918),
    2: (7.16, 0.57, 1.934187),
    3: (0.45, 5.3, 1.077601),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, -0.00690936, -0.000233335, -0.000303337, 4.13358e-05),
    12: (0.0, 0.00378672, -0.000739104, 0.000977894, 6.87146e-06),
    17: (0.0, -0.013284, -0.000556828, -0.000176574, 5.44032e-05),
}  # fmt: skip


def rows(d8, d16, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (11.948, 0.5, 1.6968),  # 1
        (5.328, 1.27, None),
        (30.813, 0.45, 1.6968),
        (6.338, 1.43, None),
        (-10.493, 0.41, 1.883),  # 5
        (-1954.465, 0.6, None),
        (-9.386, 0.78, 1.80518),
        (-5.266, d8, None),
        (INF, 0.77, None),
        (2.711, 0.92, 1.60311),  # 10
        (-8.179, 0.99, None),
        (59.968, 0.46, 1.61272),
        (-5.078, 0.23, 1.74077),
        (1.993, 0.58, None),
        (3.332, 0.5, 1.60342),  # 15
        (24.187, d16, None),
        (40.169, 2.06, 1.56384),
        (-3.967, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6614599B1/example-10")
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
