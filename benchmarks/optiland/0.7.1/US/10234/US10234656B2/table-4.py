"""Miniature camera lens, 6 elements, 4.32 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.3, -0.0017, -0.0286, 0.0259, -0.0279),
    2: (1.79, -0.0301, -0.00364, -0.0363, 0.0122),
    3: (0.0, -0.0308, -0.018, -0.0181, 0.00827),
    4: (-1.35, -0.0197, -0.0578, 0.0348, -0.0133),
    5: (0.0, -0.1563, 0.000818, 0.0157, 0.0146),
    6: (8.09, -0.1491, 0.0413, -0.0264, 0.0146),
    7: (-0.19, 0.154, -0.0496, 0.00345, -0.0011),
    8: (-0.89, 0.0358, 0.0262, -0.00954, 0.00056),
    9: (-1.33, -0.109, 0.0194, -0.00584, 0.00084),
    10: (-3.99, -0.0809, 0.0125, -0.00267, 0.000295),
    11: (-33.6, -0.115, 0.0168, 0.000338, -0.000131),
    12: (-8.87, -0.0586, 0.0106, -0.00092, 2.03e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.89, 0.49, 1.54),  # 1
    (6.34, 0.3, None),
    (-9.33, 0.48, 1.54),
    (-2.14, 0.04, None),
    (-35.57, 0.25, 1.64),  # 5
    (3.79, 0.55, None),
    (-2.27, 0.44, 1.64),
    (-2.11, 0.05, None),
    (3.2, 0.57, 1.64),
    (2.76, 0.35, None),  # 10
    (3.11, 0.63, 1.53),
    (1.7, 0.21, None),
    (INF, 0.21, 1.52),
    (INF, 0.69, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10234656B2/table-4")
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
