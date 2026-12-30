"""Zoom lens, 10 elements, 28.87 to 100.85 mm, f/4 to 8.76. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d8, d11, d14, d19
    1: (1.93, 8.8, 1.65, 0.73, 12.3, 6.243344),
    2: (2.03, 5.94, 4.4, 3.16, 6.16, 27.71251),
    3: (3.45, 0.89, 5.54, 5.0, 4.32, 59.42853),
}

ASPHERES = {  # surface: K, A4, A6, A8
    4: (0.2393, -1.146e-05, -2.167e-08, -2.879e-10),
    10: (4.558, -5.356e-05, -2.028e-07, -2.128e-09),
    14: (-2.794, -8.249e-05, 1.65e-07, -2.114e-10),
}  # fmt: skip


def rows(d2, d4, d8, d11, d14, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (80.9, 2.4, 1.84665),  # 1
        (-245.18, d2, None),
        (-53.0, 1.2, 1.69679),
        (23.65, d4, None),
        (15.02, 1.2, 1.84665),  # 5
        (15.55, 3.5, 1.58913),
        (-22.14, 1.0, 1.84665),
        (-51.78, d8, None),
        (INF, 3.59, None),
        (-20.71, 1.2, 1.80518),  # 10
        (-86.49, d11, None),
        (INF, 2.8, None),
        (3202.97, 4.6, 1.78589),
        (-15.18, d14, None),
        (-26.57, 1.2, 1.77249),  # 15
        (74.12, 2.2, 1.80518),
        (266.07, 2.01, None),
        (-64.2, 1.5, 1.69679),
        (-13681.8, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6236517B1/example-17")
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
