"""Zoom lens, 6 elements, 3.23138 to 8.45392 mm, f/2.8455 to 4.9351. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.16  # no value depends on it

POSITIONS = {  # d3, d8, d13, d14
    1: (4.59091, 0.54016, 0.51571, -0.000123),
    2: (2.31694, 2.04018, 0.49149, -0.001995),
    3: (0.62178, 4.81213, 0.51551, 0.00152),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, -0.011328, 0.001524, -8.1836e-05),
    2: (0.0, -0.02, 0.0018548, -0.00011687),
    3: (0.0, -0.01621, 0.0045973, -0.00039298),
    5: (-3.6735, 0.015546, -0.0016898, 0.0),
    6: (0.0, 0.0088169, 0.00078395, -0.00047145),
    8: (3.2912, -0.010175, 0.0021986, -0.0010915),
    10: (0.0, -0.008, 0.0, 0.0),
    11: (-1.8636, 0.0016784, 0.00021725, -3.6642e-05),
}  # fmt: skip


def rows(d3, d8, d13, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (-66.0069, 0.4, 1.60687),  # 1
        (1996.5066, 0.9, 1.52542),
        (4.0125, d3, None),
        (INF, 0.6563, None),
        (2.5696, 1.3432, 1.52542),  # 5
        (-3.4415, 0.9845, None),
        (-8.1032, 1.2113, 1.60687),
        (3.3418, d8, None),
        (15.8235, 0.1, 1.60687),
        (6.9465, 1.1972, 1.52542),  # 10
        (-3.809, 0.8, None),
        (INF, 0.5, 1.51633),
        (INF, d13, None),
        (INF, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7289273B2/embodiment-3")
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
