"""Projection lens, 6 elements, 1 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.051  # no value depends on it

ASPHERES = {  # surface: K, A4, A5, A6, A7, A8, A9, A10
    1: (0.0, 2.3142, -4.3386, 2.7167, -0.035988, -1.1532, -0.47941, 1.0746),
    2: (0.0, 2.1512, -1.7147, -3.0047, 0.70391, 1.1936, -0.20729, -2.8116),
    11: (0.0, 0.04956, -0.36276, 0.35599, -0.11875, -0.1808, -0.10866, 0.056967),
    12: (0.0, 0.28145, -0.56175, 0.50825, 0.074405, -0.29603, -0.13837, 0.09571),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (43.504, 0.15, 1.491),  # 1
    (0.884, 0.05, None),
    (0.66, 0.27, 1.8467),
    (1.381, 0.23, None),
    (INF, 0.2, None),  # 5
    (-0.417, 0.05, 1.7847),
    (1.36, 0.43, 1.6516),
    (-0.755, 0.01, None),
    (2.642, 0.34, 1.7725),
    (-1.496, 0.01, None),  # 10
    (4.054, 0.22, 1.491),
    (-2.699, 0.26, None),
    (INF, 1.49, 1.8467),
    (INF, 0.08, 1.5163),
    (INF, 0.01706169, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9285564B2/example-2")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
