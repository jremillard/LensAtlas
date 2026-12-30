"""Zoom lens, 8 elements, 28.8 to 78 mm, f/3.5 to 8.24. Optiland 0.7.1.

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
    1: (12.01, 11.86, 7.95799),
    2: (1.0, 2.5, 48.15083),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (0.0, -1.06e-05, -1.68e-07, 1.57e-09, -1.33e-11),
}  # fmt: skip


def rows(d4, d13, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (-84.53, 1.5, 1.7725),  # 1
        (18.21, 2.17, None),
        (21.31, 4.58, 1.68893),
        (150.23, d4, None),
        (39.85, 3.04, 1.49831),  # 5
        (-51.65, 0.15, None),
        (14.63, 3.25, 1.5725),
        (8638.77, 0.57, None),
        (-41.74, 5.0, 1.80518),
        (15.67, 0.45, None),  # 10
        (29.07, 3.32, 1.64769),
        (-21.54, 1.0, None),
        (INF, d13, None),
        (-83.44, 3.83, 1.585),
        (-19.54, 3.19, None),  # 15
        (-13.04, 1.5, 1.7725),
        (1897.07, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5289317A/example-5")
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
