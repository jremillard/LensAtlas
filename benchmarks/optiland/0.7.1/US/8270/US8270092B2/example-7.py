"""Projection zoom lens, 11 elements, 1 to 1.6 mm, f/1.63 to 1.9. Optiland 0.7.1.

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
    1: (1.223, 1.398, 0.107, 0.026, 0.0102511),
    2: (0.61, 0.982, 0.613, 0.543, 0.01091548),
    3: (0.466, 0.737, 0.793, 0.75, 0.010907),
}

ASPHERES = {  # surface: K, A4, A5, A6, A7, A8, A9, A10
    1: (0.6816, 0.40205, -0.27346, 0.056557, 0.0, 0.015457, 0.0, -0.0027008),
    2: (3.9992, 0.35659, -0.27158, 0.071059, 0.0, 0.0013387, 0.0, 0.0015767),
}  # fmt: skip


def rows(d4, d8, d10, d19, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (-2.313, 0.249, 1.491),  # 1
        (-2.91, 0.265, None),
        (-2.61, 0.078, 1.713),
        (1.726, d4, None),
        (34.419, 0.267, 1.7995),  # 5
        (-3.845, 0.01, None),
        (2.153, 0.23, 1.7995),
        (10.225, d8, None),
        (2.026, 0.207, 1.6385),
        (-23.185, d10, None),  # 10
        (-4.276, 0.052, 1.8052),
        (1.56, 0.076, None),
        (-9.979, 0.118, 1.7995),
        (-1.933, 0.076, None),
        (-0.906, 0.078, 1.8052),  # 15
        (2.411, 0.336, 1.6204),
        (-1.278, 0.171, None),
        (10.255, 0.28, 1.7552),
        (-2.123, d19, None),
        (3.466, 0.253, 1.6516),  # 20
        (-5.305, 0.637, None),
        (INF, 1.229, 1.5163),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8270092B2/example-7")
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
