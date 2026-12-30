"""Projection zoom lens, 11 elements, 1 to 1.6 mm, f/1.71 to 2.09. Optiland 0.7.1.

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
    1: (1.04, 1.196, 0.102, 0.025, -0.002382182),
    2: (0.538, 0.624, 0.709, 0.483, -0.001936403),
    3: (0.421, 0.345, 0.921, 0.666, -0.001259609),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-81.0, 0.18043, -0.12492, 0.08935, -0.024146),
    2: (0.0, 0.15578, -0.16356, 0.13512, -0.05691),
}  # fmt: skip


def rows(d4, d8, d10, d19, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (-9.783, 0.215, 1.491),  # 1
        (INF, 0.438, None),
        (-2.442, 0.077, 1.6584),
        (1.557, d4, None),
        (-24.079, 0.151, 1.8061),  # 5
        (-3.224, 0.005, None),
        (1.835, 0.195, 1.834),
        (8.674, d8, None),
        (1.941, 0.169, 1.4875),
        (-15.221, d10, None),  # 10
        (-2.269, 0.051, 1.8052),
        (1.758, 0.065, None),
        (-9.479, 0.146, 1.6385),
        (-1.284, 0.06, None),
        (-0.816, 0.077, 1.8052),  # 15
        (2.738, 0.337, 1.6516),
        (-1.23, 0.046, None),
        (10.442, 0.269, 1.8052),
        (-1.998, d19, None),
        (3.357, 0.243, 1.6031),  # 20
        (-4.731, 0.623, None),
        (INF, 1.343, 1.5163),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8270092B2/example-1")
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
