"""Zoom lens, 9 elements, 1 to 2.89 mm, f/2.4 to 4.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d16, d20
    1: (3.23, 0.74, 0.7277221),
    2: (0.74, 2.3, 0.7259873),
    3: (0.3, 3.1, 0.722813),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -0.0343194, -0.0203616, 0.00493345, -0.00315447),
    8: (-0.767909, -0.0184587, -0.00591127, -0.00540833, 0.0),
}  # fmt: skip


def rows(d6, d16, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (6.938, 0.3254, 1.6935),  # 1
        (1.814, 0.1472, None),
        (4.6905, 0.1415, 1.77),
        (1.2569, 0.444, None),
        (1.9246, 0.3254, 1.84666),  # 5
        (4.4613, d6, None),
        (INF, 0.2122, None),
        (2.3116, 0.2264, 1.6935),
        (5.6698, 0.0965, None),
        (1.4815, 0.283, 1.8),  # 10
        (61.7896, 0.0483, None),
        (7.5386, 0.283, 1.83),
        (-4.5462, 0.14, 1.80518),
        (0.9699, 0.283, None),
        (3.9362, 0.2264, 1.60311),  # 15
        (-3.6506, d16, None),
        (5.5818, 0.2405, 1.60311),
        (-7.2676, 0.1095, None),
        (INF, 0.4839, 1.51633),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6308011B1/example-8")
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
