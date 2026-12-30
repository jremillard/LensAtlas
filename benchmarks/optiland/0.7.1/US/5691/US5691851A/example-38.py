"""Zoom lens, 5 elements, 24.5 to 58.02 mm, f/4.2 to 7.5. Optiland 0.7.1.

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

POSITIONS = {  # d2, d4, d7, d9, d11
    1: (8.61, 1.44, 0.8, 13.33, 7.413419),
    2: (13.49, 4.47, 3.5, 0.63, 34.188268),
    3: (0.8, 5.24, 5.98, 1.24, 45.849384),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (6.135, -3.311e-05, -9.547e-07, -6.93e-09),
    9: (-2.592, -0.0001308, 3.294e-07, -1.223e-09),
    10: (0.2602, -9.223e-06, 2.078e-07, -5.088e-10),
}  # fmt: skip


def rows(d2, d4, d7, d9, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (-131.38, 1.1, 1.48749),  # 1
        (23.63, d2, None),
        (12.94, 2.0, 1.6516),
        (211.88, d4, None),
        (INF, 4.16, None),  # 5
        (-18.95, 1.3, 1.80518),
        (324.51, d7, None),
        (198.78, 5.6, 1.7725),
        (-13.46, d9, None),
        (-16.9, 1.4, 1.60729),  # 10
        (-116.03, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5691851A/example-38")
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
