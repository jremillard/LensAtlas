"""Zoom lens, 12 elements, 18.7 to 53.4 mm, f/3.6 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.94  # no value depends on it

POSITIONS = {  # d7, d12, d17, d22
    1: (31.87, 2.6, 11.09, 37.589559),
    2: (9.65, 7.96, 5.73, 53.089409),
    3: (2.18, 12.19, 1.5, 70.684002),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.0, 3.1326e-05, 7.0791e-08, -7.5481e-11, 1.2273e-12),
}  # fmt: skip


def rows(d7, d12, d17, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (119.035, 1.9, 1.5168),  # 1
        (15.0, 0.2, 1.5539),
        (12.8, 10.4, None),
        (-437.199, 1.7, 1.5891),
        (32.272, 0.4, None),  # 5
        (24.794, 3.4, 1.7552),
        (57.814, d7, None),
        (25.9, 1.2, 1.8467),
        (15.477, 4.6, 1.54),
        (-38.388, 0.1, None),  # 10
        (27.92, 2.3, 1.5174),
        (62.795, d12, None),
        (INF, 2.9, None),
        (-35.9, 2.8, 1.8503),
        (-10.5, 0.9, 1.816),  # 15
        (100.889, 4.6, None),
        (INF, d17, None),
        (-300.0, 3.0, 1.4875),
        (-23.887, 0.1, None),
        (98.237, 5.3, 1.4875),  # 20
        (-17.144, 1.4, 1.8503),
        (-39.167, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10437026B2/example-8")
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
