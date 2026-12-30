"""Video lens, 10 elements, 1 to 5.7 mm, f/2 to 2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d13, d19
    1: (0.23, 1.73, 0.8, 0.6803089),
    2: (1.31, 0.65, 0.3, 1.170598),
    3: (1.77, 0.18, 0.8, 0.6900512),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, -0.064745, 0.0035672, -0.031136),
    17: (0.0, -0.028575, 0.049353, -0.34225),
}  # fmt: skip


def rows(d5, d10, d13, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (11.7467, 0.136, 1.80518),  # 1
        (2.97, 0.5136, 1.60311),
        (-7.339, 0.0302, None),
        (2.1859, 0.3172, 1.7725),
        (5.6298, d5, None),  # 5
        (-128.7751, 0.0755, 1.7859),
        (0.7747, 0.3215, None),
        (-1.1398, 0.0755, 1.51742),
        (1.1398, 0.2417, 1.84666),
        (23.6055, d10, None),  # 10
        (INF, 0.18, None),
        (1.5626, 0.423, 1.58313),
        (-8.0568, d13, None),
        (2.2319, 0.0755, 1.84666),
        (0.9784, 0.0346, None),  # 15
        (1.1519, 0.5136, 1.58313),
        (-2.1947, 0.7553, None),
        (INF, 0.8459, 1.51633),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5138492A/numerical-example-8")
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
