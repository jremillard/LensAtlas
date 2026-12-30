"""Zoom lens, 10 elements, 28.8 to 77.38 mm, f/3.5 to 4.5. Optiland 0.7.1.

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

POSITIONS = {  # d6, d11, d15, d19
    1: (40.21, 1.96, 17.67, 40.66372),
    2: (12.05, 9.96, 9.67, 48.6626),
    3: (1.58, 17.96, 1.67, 56.65837),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    19: (0.0, 4.7416e-06, 3.16871e-08, -1.19894e-10, 2.29582e-13),
}  # fmt: skip


def rows(d6, d11, d15, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (67.09, 1.8, 1.7725),  # 1
        (27.602, 6.8, None),
        (-912.555, 1.6, 1.7725),
        (36.134, 0.1, None),
        (31.918, 3.9, 1.80518),  # 5
        (73.004, d6, None),
        (48.711, 1.5, 1.84666),
        (22.792, 4.0, 1.6968),
        (-89.964, 0.1, None),
        (31.729, 3.1, 1.6968),  # 10
        (248.913, d11, None),
        (INF, 1.75, None),
        (-51.342, 2.1, 1.80518),
        (-23.117, 1.3, 1.60311),
        (38.796, d15, None),  # 15
        (76.641, 1.3, 1.84666),
        (29.24, 0.45, None),
        (32.398, 5.0, 1.58313),
        (-45.125, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5576890A/example-3")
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
