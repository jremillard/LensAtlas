"""Zoom lens, 13 elements, 5.9984 to 69.758 mm, f/2.874 to 2.822. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.3  # no value depends on it

POSITIONS = {  # d5, d12, d18, d22, d24
    1: (0.7, 35.55, 10.433, 2.0, 3.674182),
    2: (27.714, 8.536, 4.389, 8.045, 3.671919),
    3: (34.15, 2.1, 8.251, 4.183, 3.672256),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    12: (0.0, -8.15595e-05, -3.16042e-09, 1.009e-10, -6.29871e-10, -1.5038e-12, 7.22389e-13, -1.15777e-14),
    16: (-3.06222, 4.21327e-06, -4.47096e-07, 3.80739e-08, -1.36889e-08, 4.95837e-10, 3.0449e-11, -1.56635e-12),
    22: (0.0, 6.48865e-05, -2.30334e-06, 4.61871e-08, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d12, d18, d22, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (64.727, 1.5, 1.84666),  # 1
        (38.056, 7.8, 1.4565),
        (-389.481, 0.15, None),
        (35.815, 4.7, 1.7725),
        (109.932, d5, None),  # 5
        (109.932, 0.7, 1.835),
        (8.132, 4.8, None),
        (-29.0, 0.7, 1.6968),
        (-500.0, 0.26, None),
        (33.603, 2.8, 1.84666),  # 10
        (-28.488, 1.25, 1.60602),
        (43.0, d12, None),
        (INF, 1.7, None),
        (13.825, 1.8, 1.72916),
        (749.774, 4.56, None),  # 15
        (14.65, 1.9, 1.66547),
        (-700.0, 0.7, 1.84666),
        (12.467, d18, None),
        (17.145, 2.45, 1.6968),
        (-16.344, 1.2, 1.835),  # 20
        (200.0, 2.15, 1.5145),
        (-38.056, d22, None),
        (INF, 2.7, 1.51633),
        (INF, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7139130B2/example-3")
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
