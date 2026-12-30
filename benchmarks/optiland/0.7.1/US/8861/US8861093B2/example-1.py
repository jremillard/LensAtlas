"""Zoom lens, 6 elements, 5.15 to 24.23 mm, f/2.83 to 7.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.26  # no value depends on it

POSITIONS = {  # d4, d10, d12
    1: (16.71, 5.0, 2.75),
    2: (3.39, 14.12, 2.52),
    3: (0.47, 23.19, 2.34),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 0.000127407, 3.26078e-06, -1.64099e-07, 2.83084e-09, -1.72672e-11),
    2: (-0.219503, 0.000162728, 1.06193e-05, -2.48633e-07, 1.45984e-09, 6.10273e-11),
    5: (0.569257, -0.00114859, -4.99588e-05, -1.33037e-06, -3.24329e-08, 0.0),
    6: (5.33718, 0.000399345, -2.60507e-05, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (-244.0, 0.7, 1.84954),  # 1
        (7.4, 1.88, None),
        (9.022, 1.45, 1.92286),
        (13.95, d4, None),
        (6.285, 1.35, 1.62263),  # 5
        (-21.918, 0.28, None),
        (INF, -0.18, None),
        (11.3, 2.1, 1.804),
        (-4.98, 0.4, 1.64769),
        (3.67, d10, None),  # 10
        (67.232, 1.55, 1.6968),
        (-17.5, d12, None),
        (INF, 0.95, 1.51633),
        (INF, 0.78, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8861093B2/example-1")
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
