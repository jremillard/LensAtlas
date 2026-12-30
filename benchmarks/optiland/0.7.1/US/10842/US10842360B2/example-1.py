"""Endoscope objective, 10 elements, 1.442 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 8
EPD = 0.071  # no value depends on it

POSITIONS = {  # d5, d10, d22
    1: (0.21, 0.72, 0.018045),
    2: (0.68, 0.25, 0.015783),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.803790546, 0.000754607261, 0.000560340795, -0.000185655955),
    2: (-0.113771745, 0.00251411174, -0.000725176861, 0.00459260377),
}  # fmt: skip


def rows(d5, d10, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (2.9142, 0.4, 1.81078),  # 1
        (1.0606, 0.84, None),
        (-18.377, 0.5, 2.01169),
        (2.634, 1.2, 1.85504),
        (-8.532, d5, None),  # 5
        (INF, 0.3, 1.523),
        (INF, 0.03, None),
        (INF, 0.11, None),
        (INF, 0.35, 1.65425),
        (-35.645, d10, None),  # 10
        (INF, 0.4, 2.01169),
        (9.972, 0.78, 1.80642),
        (-3.375, 0.08, None),
        (24.688, 0.9, 1.73234),
        (-2.782, 0.53, 1.93429),  # 15
        (-5.625, 1.2453, None),
        (3.375, 1.3, 1.73234),
        (-3.375, 0.35, 2.01169),
        (8.042, 0.856, None),
        (INF, 0.5, 1.51825),  # 20
        (INF, 0.4, 1.507),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10842360B2/example-1")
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
