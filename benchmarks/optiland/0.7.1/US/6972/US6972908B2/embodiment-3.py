"""Compact zoom lens for a small camera, 6 elements, 100 to 275 mm (scaled). Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d10, d14
    1: (147.47, 37.2, 10.49632),
    2: (20.18, 173.59, 12.68701),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    1: (0.0, 6.9551e-07, 4.8444e-07, -6.305e-10, -9.8964e-11, 1.3688e-12, -3.2318e-14, 4.7604e-16, -2.1231e-18),
    2: (0.0, -5.3888e-07, 1.8159e-07, 9.2717e-10, 1.4389e-10, -7.4494e-13, -1.3405e-13, 1.319e-15, 1.8495e-18),
    6: (0.0, 0.0, -9.6432e-08, 0.0, 3.8437e-10, 0.0, -1.24e-13, 0.0, 1.3914e-16),
    7: (0.0, 0.0, 1.4972e-06, 0.0, 6.6766e-10, 0.0, -5.4311e-13, 0.0, 8.4485e-16),
}  # fmt: skip


def rows(d4, d10, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (-230.3, 14.84, 1.51),  # 1
        (69.8, 21.59, None),
        (104.8, 31.04, 1.81),
        (220.0, d4, None),
        (INF, -7.9, None),  # 5
        (59.5, 39.32, 1.57),
        (-122.3, 3.86, None),
        (-572.2, 28.92, 1.86),
        (1926.3, 29.88, 1.86),
        (70.2, d10, None),  # 10
        (189.9, 42.41, 1.52),
        (-259.0, 19.28, None),
        (INF, 9.64, 1.52),
        (INF, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6972908B2/embodiment-3")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
print(json.dumps(out))
