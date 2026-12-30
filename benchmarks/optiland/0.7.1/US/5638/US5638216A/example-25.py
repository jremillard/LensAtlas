"""Zoom lens, 9 elements, 1 to 11.4 mm, f/1.8 to 2.8. Optiland 0.7.1.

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

POSITIONS = {  # d5, d11, d14, d20
    1: (0.16, 3.68, 1.35, 0.81121),
    2: (2.32, 1.53, 0.45, 1.709815),
    3: (3.58, 0.26, 1.35, 0.821621),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (2.2539, -0.026949, -0.0034612, -0.0052691, 0.0010941),
    18: (2.5205, 0.002615, -0.0020156, -0.012918, 0.0031896),
}  # fmt: skip


def rows(d5, d11, d14, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (7.3289, 0.2222, 1.84666),  # 1
        (4.2564, 0.9444, 1.60311),
        (-1257.6119, 0.037, None),
        (3.7131, 0.5556, 1.6968),
        (8.8384, d5, None),  # 5
        (6.2649, 0.0926, 1.7725),
        (0.9921, 0.5706, None),
        (-2.0295, 0.0926, 1.6968),
        (4.9998, 0.2037, None),
        (3.1169, 0.2963, 1.84666),  # 10
        (36.3877, d11, None),
        (INF, 0.2037, None),
        (2.7176, 0.5556, 1.58313),
        (-9.56, d14, None),
        (2.9672, 0.0926, 1.84666),  # 15
        (1.4196, 0.0707, None),
        (1.6523, 0.7222, 1.58313),
        (-3.5114, 1.2037, None),
        (INF, 0.9815, 1.51633),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5638216A/example-25")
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
