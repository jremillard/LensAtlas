"""Zoom lens, 6 elements, 39.299 to 110.99 mm, f/4.76 to 10.99. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d12
    1: (13.84, 9.2),
    2: (5.4, 36.17),
    3: (1.31, 73.17),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (8.738, 5.85022e-05, 3.29986e-07, 1.34418e-08, -3.1995e-10, 4.33013e-12),
    8: (-12.046, -3.71916e-05, -9.91111e-08, -8.1092e-09, 9.65865e-11, -7.35132e-13),
}  # fmt: skip


def rows(d6, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (104.803, 1.45, 1.6935),  # 1
        (34.457, 3.97, None),
        (45.826, 1.7, 1.69895),
        (19.401, 8.44, 1.51633),
        (-13.516, 1.0, None),  # 5
        (INF, d6, None),
        (-117.332, 1.74, 1.63246),
        (55.62, 1.25, None),
        (29.778, 3.6, 1.53172),
        (-36.624, 4.39, None),  # 10
        (-11.525, 1.58, 1.72916),
        (-131.72, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6480342B1/embodiment-7")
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
