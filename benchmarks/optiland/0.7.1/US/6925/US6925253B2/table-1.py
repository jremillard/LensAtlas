"""Zoom lens for a digital still camera, 5.3-15.9 mm, f/2.76-4.85, table 1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.27  # no value depends on it

POSITIONS = {  # d6, d14, d16, d18
    1: (17.139, 4.768, 1.4, 2.437374),
    2: (6.924, 9.701, 1.455, 2.419825),
    3: (1.036, 18.306, 1.497, 2.407509),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-0.527532, -0.00038883, -9.97691e-06, 1.91208e-07, -1.143e-08),
    8: (-0.083655, -0.000146408, -8.93905e-07, -1.30355e-07, 3.91244e-09),
    13: (0.0, -6.85762e-05, -6.24238e-06, 1.67948e-07, 3.2691e-08),
}  # fmt: skip


def rows(d6, d14, d16, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (16.64, 1.1, 1.7725),  # 1
        (5.698, 2.136, None),
        (29.254, 1.06, 1.60602),
        (8.171, 2.102, None),
        (12.952, 2.0, 1.74077),  # 5
        (66.291, d6, None),
        (INF, 1.0, None),
        (8.269, 2.0, 1.60602),
        (INF, 1.355, None),
        (9.932, 2.204, 1.6968),  # 10
        (51.28, 0.91, 1.80518),
        (5.653, 1.0, None),
        (16.39, 1.7, 1.60602),
        (-30.168, d14, None),
        (19.235, 1.56, 1.5168),  # 15
        (-152.973, d16, None),
        (INF, 2.26, 1.5168),
        (INF, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6925253B2/table-1")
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
