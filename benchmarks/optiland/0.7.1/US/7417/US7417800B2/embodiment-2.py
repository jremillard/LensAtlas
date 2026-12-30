"""Zoom lens, 9 elements, 6.28 to 16.60 mm, f/2.9 to 5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.31  # no value depends on it

POSITIONS = {  # d7, d15, d17, d19, d23
    1: (12.42, 3.5, 1.71, 3.56, 0.583244),
    2: (7.15, 7.7, 5.51, 0.84, 0.571199),
    3: (0.5, 6.54, 12.76, 1.39, 0.568092),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -0.00015414, -4.178e-06, 1.5665e-08),
    9: (0.0, -2.2838e-05, 7.0463e-07, 0.0),
    10: (0.0, 0.00023841, 0.0, 0.0),
    18: (0.0, -0.00079203, 0.0, 0.0),
    19: (0.0, -6.2617e-05, -7.6557e-06, 3.1585e-07),
}  # fmt: skip


def rows(d7, d15, d17, d19, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (INF, 0.8, 1.8061),  # 1
        (7.773, 2.02, None),
        (INF, 6.8, 1.84666),
        (INF, 0.2, None),
        (17.55, 0.7, 1.66657),  # 5
        (10.144, 1.41, 1.84666),
        (21.616, d7, None),
        (INF, 0.5, None),
        (8.008, 1.64, 1.58375),
        (-39.545, 1.16, None),  # 10
        (5.431, 1.57, 1.48912),
        (10.432, 0.6, 1.80586),
        (3.401, 0.2, None),
        (3.592, 1.2, 1.56174),
        (4.983, d15, None),  # 15
        (13.062, 1.24, 1.61244),
        (40.846, d17, None),
        (-15.286, 1.81, 1.6935),
        (-8.972, d19, None),
        (INF, 0.5, 1.51633),  # 20
        (INF, 0.51, None),
        (INF, 0.3, 1.51633),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7417800B2/embodiment-2")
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
