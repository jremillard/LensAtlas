"""Zoom lens, 6 elements, 5.15 to 28 mm, f/3.5 to 7.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.26  # no value depends on it

POSITIONS = {  # d4, d10, d12
    1: (16.71, 3.94, 2.75),
    2: (3.87, 13.17, 2.32),
    3: (0.36, 25.8, 2.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 0.000193428, 4.6272e-06, -2.39825e-07, 3.89688e-09, -2.57932e-11),
    2: (0.0176121, 0.000159556, 1.56727e-05, -6.44288e-07, 1.96194e-08, -3.58599e-10),
    5: (1.01292, -0.000498722, 7.46824e-05, -3.05102e-06, -8.70046e-08, 0.0),
    6: (7.96479, 0.000628257, 9.22628e-05, -8.70775e-06, 0.0, 0.0),
    7: (-0.0194418, -7.50433e-05, -1.05487e-05, -6.37663e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (-200.369, 0.7, 1.84954),  # 1
        (7.341, 1.88, None),
        (9.027, 1.45, 1.92286),
        (13.985, d4, None),
        (6.865, 1.26, 1.61881),  # 5
        (-40.897, 0.1, None),
        (7.42, 2.27, 1.83481),
        (-5.252, 0.34, 1.738),
        (3.812, 1.05, None),
        (INF, d10, None),  # 10
        (49.186, 1.55, 1.713),
        (-20.077, d12, None),
        (INF, 0.8, 1.51633),
        (INF, 0.78, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8861093B2/example-2")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
