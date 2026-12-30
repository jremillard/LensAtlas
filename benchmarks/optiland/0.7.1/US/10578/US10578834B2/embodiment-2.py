"""Miniature camera lens, 6 elements, 3.78 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-1.1396, -0.038643, 0.092473, -0.00030443, 0.0084665, -0.12665, 0.2694, -0.12367),
    2: (-8.4569, -0.25535, 0.26418, 0.2514, -0.50643, 0.012881, 0.53953, -0.18863),
    3: (0.028816, -0.44036, 0.17729, -0.21328, -0.10955, 0.12282, 0.15764, -0.2),
    4: (0.64953, 0.011649, -0.28818, 0.14, 0.0025481, -0.027329, -0.055039, 0.026442),
    5: (-0.25525, -0.23658, 0.16861, -0.001036, -0.021524, -0.018072, -0.0013438, 0.0053487),
    6: (-0.15893, -0.27191, 0.19842, -0.04732, -0.0013024, -0.0083718, -5.5014e-05, 0.0040343),
    7: (-10.698, -0.017432, -0.010158, 0.034225, -0.0092429, -0.0055871, 0.00036111, 0.00059063),
    8: (-1.0743, -0.005454, -0.0087917, 0.011458, 0.0021101, -0.00025154, -0.00018179, -0.00036164),
    9: (-31.726, -0.031697, 0.0069455, 0.00024176, 0.00079849, 0.00010883, -0.00013041, 1.4445e-05),
    10: (1.6306, 0.027572, -0.011814, 0.0038189, -0.0001982, 6.738e-05, 5.1682e-05, -1.6099e-05),
    11: (-5.5538, -0.092366, 0.015431, -0.0031834, 0.00014616, 7.8233e-05, 1.3847e-05, -3.6083e-06),
    12: (-4.111, -0.061574, 0.012211, -0.0019853, 0.00013066, 4.6498e-06, -7.748e-07, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.623, 0.235, 1.5352),  # 1
    (1.574, 0.083, None),
    (1.054, 0.3, 1.5935),
    (1.822, 0.295, None),
    (2.71, 0.23, 1.6713),  # 5
    (1.811, 0.233, None),
    (6.266, 0.766, 1.5352),
    (-2.172, 0.663, None),
    (-2.49, 0.4, 1.6613),
    (-4.15, 0.259, None),  # 10
    (1.282, 0.491, 1.729),
    (1.009, 0.534, None),
    (INF, 0.21, 1.5168),
    (INF, 0.5, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10578834B2/embodiment-2")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
