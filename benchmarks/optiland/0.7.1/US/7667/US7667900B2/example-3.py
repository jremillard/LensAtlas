"""Zoom lens, 5 elements, 6.5 to 21 mm, f/3.37 to 6.84. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.33  # no value depends on it

POSITIONS = {  # d4, d10, d14
    1: (9.8452, 10.35216, 1.779691),
    2: (4.18087, 15.35216, 1.779852),
    3: (0.28477, 26.46327, 1.780403),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.8199, 1.755e-05, -3.2348e-06, -3.8391e-07, 2.2631e-08),
    5: (-0.7746, -3.0393e-06, 1.4038e-06, -7.3224e-08, 1e-16),
}  # fmt: skip


def rows(d4, d10, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (-112.3306, 0.8, 1.8061),  # 1
        (4.2371, 1.7, None),
        (8.5683, 1.6, 1.80809),
        (28.7483, d4, None),
        (5.389, 1.8, 1.6097),  # 5
        (19.7297, 1.2458, None),
        (13.9576, 1.0, 1.84666),
        (5.4653, 0.24, None),
        (10.3653, 2.4, 1.618),
        (-10.7596, d10, None),  # 10
        (INF, 0.4, 1.51633),
        (INF, 0.4, None),
        (INF, 0.5, 1.51633),
        (INF, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7667900B2/example-3")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
