"""Projection zoom lens, 11 elements, 1 to 1.6 mm, f/1.61 to 1.82. Optiland 0.7.1.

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
    1: (1.263, 1.764, 0.208, 0.026, 0.01107153),
    2: (0.644, 1.196, 0.876, 0.54, 0.01066124),
    3: (0.511, 0.889, 1.084, 0.771, 0.01104682),
}

ASPHERES = {  # surface: K, A4, A5, A6, A7, A8, A9, A10
    1: (-34.4435, 0.08696, 0.026037, -0.053858, -0.0027447, 0.020862, -0.0027054, -0.0012015),
    2: (-74.279, 0.091219, 0.04867, -0.093562, -0.018541, 0.054274, -0.0063744, -0.0065984),
}  # fmt: skip


def rows(d4, d8, d10, d19, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (-4.189, 0.239, 1.491),  # 1
        (-7.999, 0.624, None),
        (-3.033, 0.075, 1.7725),
        (2.02, d4, None),
        (-12.714, 0.217, 1.834),  # 5
        (-3.517, 0.005, None),
        (2.497, 0.246, 1.7995),
        (14.047, d8, None),
        (2.63, 0.235, 1.6385),
        (-9.892, d10, None),  # 10
        (-2.645, 0.052, 1.8052),
        (2.055, 0.07, None),
        (-18.759, 0.149, 1.7995),
        (-1.737, 0.082, None),
        (-0.931, 0.079, 1.8052),  # 15
        (4.073, 0.357, 1.6204),
        (-1.434, 0.01, None),
        (18.073, 0.336, 1.7552),
        (-1.877, d19, None),
        (3.898, 0.308, 1.6031),  # 20
        (-5.161, 0.835, None),
        (INF, 1.241, 1.5163),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8270092B2/example-8")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, 0.0, *terms],  # starts with r^1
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
