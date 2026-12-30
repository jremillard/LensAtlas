"""Zoom lens, 11 elements, 1 to 5.5 mm, f/1.8 to 2.4. Optiland 0.7.1.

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

POSITIONS = {  # d5, d10, d15, d21
    1: (0.13, 1.29, 0.85, 0.8365078),
    2: (1.86, 0.57, 0.66, 1.019785),
    3: (2.87, 0.15, 1.12, 0.564574),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, -0.01728, -0.009754, 0.04633),
    19: (0.0, 0.0682, -0.01088, -0.01864),
}  # fmt: skip


def rows(d5, d10, d15, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (9.019, 0.139, 1.80518),  # 1
        (3.562, 0.524, 1.51633),
        (-13.507, 0.021, None),
        (3.048, 0.353, 1.65844),
        (12.925, d5, None),  # 5
        (6.54, 0.085, 1.834),
        (0.804, 0.24, None),
        (-0.914, 0.085, 1.51823),
        (1.354, 0.246, 1.84666),
        (-4.285, d10, None),  # 10
        (INF, 0.1443, None),
        (1.745, 0.449, 1.62299),
        (-1.587, 0.061, None),
        (-1.301, 0.085, 1.80518),
        (-3.268, d15, None),  # 15
        (2.49, 0.085, 1.84666),
        (1.418, 0.016, None),
        (1.498, 0.46, 1.60311),
        (-2.049, 0.535, None),
        (INF, 0.642, 1.51633),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5134524A/example-15")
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
