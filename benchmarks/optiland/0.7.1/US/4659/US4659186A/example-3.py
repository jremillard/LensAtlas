"""Zoom lens, 7 elements, 40 to 60 mm, f/4.5 to 5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d13
    1: (27.19, 4.979387),
    2: (21.02, 17.021066),
    3: (16.91, 29.048488),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, -1.775e-06, 3.859e-09, 6.606e-13, -4.289e-13),
}  # fmt: skip


def rows(d9, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (31.82, 1.79, 1.7725),  # 1
        (-403.16, 0.84, None),
        (-18.59, 4.29, 1.79952),
        (42.51, 1.04, None),
        (-332.93, 1.55, 1.7725),  # 5
        (-28.21, 0.15, None),
        (109.47, 1.0, 1.6727),
        (33.28, 4.44, 1.60311),
        (-18.91, d9, None),
        (-26.71, 1.0, 1.755),  # 10
        (96.39, 0.59, None),
        (219.29, 4.19, 1.66892),
        (-105.1, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4659186A/example-3")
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
