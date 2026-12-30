"""Zoom lens, 10 elements, 39.33 to 101.33 mm, f/3.7 to 8.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d13, d19
    1: (4.977, 11.863, 7.224699),
    2: (10.5, 6.34, 23.104913),
    3: (14.438, 2.402, 48.048),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, 7.4033e-05, 2.2319e-07, 8.1507e-09),
}  # fmt: skip


def rows(d4, d13, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (18.192, 1.2, 1.80518),  # 1
        (14.122, 0.3, None),
        (13.496, 3.11, 1.48749),
        (43.172, d4, None),
        (INF, 2.1, None),  # 5
        (-13.126, 1.2, 1.7725),
        (25.337, 3.4, 1.72825),
        (-14.037, 0.15, None),
        (50.643, 2.77, 1.51633),
        (-18.866, 1.0, None),  # 10
        (-12.488, 1.2, 1.80518),
        (68.215, 4.93, 1.6968),
        (-12.551, d13, None),
        (-34.591, 3.21, 1.84666),
        (-18.286, 0.5, None),  # 15
        (-19.854, 1.54, 1.7725),
        (1393.673, 3.7, None),
        (-22.077, 1.85, 1.7725),
        (-93.899, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5166828A/embodiment-4")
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
