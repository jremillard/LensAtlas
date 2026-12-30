"""Miniature camera lens, 5 elements, 3.63 mm, f/1.17. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5  # not given in the patent
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 0.0002619, 1.54e-05, 8.507e-06, 5.916e-08, -2.389e-08),
    2: (0.061, -0.0002581, -4.353e-05, 5.451e-06, 3.076e-06, 5.267e-08),
    3: (-0.003981, -0.003463, -0.0002546, -1.673e-05, -2.546e-07, 2.474e-07),
    5: (0.0, 0.0004113, -0.0001708, -2.565e-05, 8.466e-08, 1.321e-06),
    6: (0.0, -0.001013, 0.0007391, -0.0001597, -3.815e-05, 1.202e-05),
    7: (0.0, 0.003056, -0.0002937, -7.596e-05, -3.376e-06, 4.252e-06),
    8: (0.842, -0.008148, -0.0002056, 5.995e-05, 2.333e-05, 6.343e-06),
    9: (0.0, 0.007904, -0.001777, 4.417e-05, 2.59e-05, -2.6e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (12.217, 0.23, 1.53),  # 1
    (3.999, 3.239, None),
    (4.885, 2.5, 1.53),
    (INF, 2.551, 1.53),
    (-4.934, 0.05, None),  # 5
    (5.952, 1.984, 1.53),
    (-16.639, 2.126, None),
    (-3.123, 0.2, 1.53),
    (-30.474, 0.372686, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12699255B2/table-2")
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
