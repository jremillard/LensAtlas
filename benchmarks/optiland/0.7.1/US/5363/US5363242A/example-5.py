"""Zoom lens, 9 elements, 1 to 7.6 mm, f/1.85 to 2.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d19
    1: (0.2, 2.5, 1.110387),
    2: (2.49, 0.21, 1.114505),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, -0.02383, 0.01136, -0.01621),
    17: (0.0, -0.009301, 0.01022, -0.0372),
}  # fmt: skip


def rows(d5, d10, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (5.765, 0.1562, 1.80518),  # 1
        (2.765, 0.5625, 1.60311),
        (30.627, 0.0417, None),
        (2.864, 0.4167, 1.7725),
        (8.578, d5, None),  # 5
        (4.004, 0.125, 1.883),
        (0.767, 0.4543, None),
        (-1.421, 0.125, 1.51742),
        (1.221, 0.2917, 1.84666),
        (44.58, d10, None),  # 10
        (INF, 0.2188, None),
        (4.879, 0.4792, 1.58313),
        (-3.472, 1.0, None),
        (2.982, 0.1458, 1.84666),
        (1.256, 0.0103, None),  # 15
        (1.304, 0.875, 1.58313),
        (-2.467, 0.8333, None),
        (INF, 0.8333, 1.51633),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5363242A/example-5")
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
print(json.dumps(out))
