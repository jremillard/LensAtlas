"""Zoom lens, 8 elements, 36 to 68 mm, f/3.6 to 6.3. Optiland 0.7.1.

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

POSITIONS = {  # d4, d13, d17
    1: (5.89, 8.99, 12.3626),
    2: (0.99, 2.29, 39.96544),
}

ASPHERES = {  # surface: K, A2, A3, A4, A5, A6, A7, A8, A9, A10
    3: (0.0, -0.000789, -8.18e-06, -1.93e-05, 4.72e-07, -1.07e-07, -8.36e-09, 5.91e-10, 7.52e-11, -9.75e-12),
    16: (0.0, -0.0578, 3.88e-05, -0.000152, 1.04e-06, -4.68e-07, -3.58e-08, -6.69e-10, 7.55e-10, -1.6e-10),
}  # fmt: skip


def rows(d4, d13, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (-65.83, 1.21, 1.72),  # 1
        (23.22, 0.14, None),
        (16.92, 2.55, 1.68893),
        (35.47, d4, None),
        (23.8, 3.03, 1.57135),  # 5
        (-48.05, 0.19, None),
        (12.58, 2.37, 1.57135),
        (42.04, 0.7, None),
        (-43.93, 2.76, 1.84666),
        (14.15, 0.74, None),  # 10
        (24.43, 3.2, 1.68893),
        (-20.77, 1.0, None),
        (INF, d13, None),
        (-21.46, 2.82, 1.59551),
        (-11.56, 2.51, None),  # 15
        (-1767.75, 1.27, 1.58913),
        (-69.54, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5270866A/example-17")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^1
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
