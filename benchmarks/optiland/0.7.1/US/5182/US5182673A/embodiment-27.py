"""Zoom lens, 10 elements, 36 to 102.003 mm, f/2.58 to 5.83. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d18
    1: (24.537, 7.107443),
    2: (9.646, 16.88),
    3: (0.8, 33.32756),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (-0.304235, -4.71204e-06, -1.80152e-08, -5.92379e-11, 4.83631e-14),
    17: (-0.154324, 8.7201e-06, 1.50669e-07, -1.20614e-09, 7.4161e-12),
}  # fmt: skip


def rows(d4, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (-66.19, 1.0, 1.835),  # 1
        (36.171, 1.068, None),
        (38.387, 4.308, 1.84666),
        (200.503, d4, None),
        (23.013, 8.716, 1.6),  # 5
        (-41.373, 0.8, 1.8503),
        (-92.635, 0.1, None),
        (22.418, 8.246, 1.57309),
        (-757.015, 0.614, None),
        (-67.261, 1.0, 1.84666),  # 10
        (15.437, 3.273, 1.497),
        (-161.713, 1.0, None),
        (INF, 9.884, None),
        (70.147, 7.673, 1.80518),
        (-12.469, 1.0, 1.883),  # 15
        (-260.008, 6.3, None),
        (-13.884, 1.0, 1.755),
        (-37.51, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5182673A/embodiment-27")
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
