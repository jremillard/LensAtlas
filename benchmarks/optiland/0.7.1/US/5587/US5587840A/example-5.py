"""Zoom lens, 6 elements, 31.1 to 89.16 mm, f/3.91 to 8.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d6, d11, d13
    1: (0.85, 2.97, 11.18, 7.470447),
    2: (7.95, 9.93, 4.23, 28.669114),
    3: (14.17, 12.88, 1.28, 49.922836),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, 0.00010266, -2.28136e-07, 2.60121e-08, -2.72152e-10),
    12: (-0.493741, 5.5037e-05, 4.3806e-07, -4.16066e-09, 1.24369e-11),
}  # fmt: skip


def rows(d4, d6, d11, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (113.172, 3.87, 1.51633),  # 1
        (-56.626, 0.15, None),
        (-51.758, 1.5, 1.805181),
        (-1251.512, d4, None),
        (13.351, 3.47, 1.621021),  # 5
        (20.288, d6, None),
        (INF, 2.65, None),
        (-8.978, 1.25, 1.805181),
        (-12.6, 0.7, None),
        (56.478, 4.71, 1.583126),  # 10
        (-12.206, d11, None),
        (-12.63, 2.51, 1.6779),
        (-180.398, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5587840A/example-5")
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
