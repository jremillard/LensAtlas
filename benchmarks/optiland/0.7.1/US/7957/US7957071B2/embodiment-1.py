"""Zoom lens, 7 elements, 5 to 20.04 mm, f/2.6 to 6.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.25  # no value depends on it

POSITIONS = {  # d6, d11, d13, d17
    1: (17.02, 4.17, 2.43, 0.587966),
    2: (7.06, 9.83, 2.09, 0.589322),
    3: (1.83, 20.87, 1.2, 0.589927),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.0, -0.0012295, 4.8935e-05, -6.0367e-07, 0.0),
    4: (-1.0, -0.0013418, 5.2036e-05, -7.6764e-07, 9.22e-10),
    7: (-1.0, 1.3222e-05, 1.3088e-05, -1.2846e-06, 0.0),
    8: (-1.0, 0.00012167, 1.4282e-05, -1.5874e-06, 0.0),
    12: (-1.0, -8.4756e-05, 4.8311e-05, -4.4751e-07, 0.0),
    13: (-1.0, 0.00024053, 3.4834e-05, 8.0658e-07, -3.2142e-08),
}  # fmt: skip


def rows(d6, d11, d13, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (62.312, 0.7, 1.7725),  # 1
        (7.598, 3.38, None),
        (73.041, 0.8, 1.54358),
        (20.704, 0.1, None),
        (18.876, 1.4, 1.92286),  # 5
        (50.96, d6, None),
        (6.688, 2.1, 1.497),
        (-15.776, 0.1, None),
        (5.62, 1.8, 1.757),
        (-14.18, 0.9, 1.8061),  # 10
        (3.484, d11, None),
        (33.208, 2.0, 1.54358),
        (-11.311, d13, None),
        (INF, 0.5, 1.51633),
        (INF, 0.51, None),  # 15
        (INF, 0.5, 1.51633),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7957071B2/embodiment-1")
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
