"""Zoom lens, 12 elements, 4.7 to 44.7 mm, f/3.48 to 5.81. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.24  # no value depends on it

POSITIONS = {  # d4, d10, d17, d19, d21
    1: (0.6, 16.6, 3.89, 3.09, 1.022053),
    2: (6.99, 4.97, 2.65, 9.58, 1.015896),
    3: (15.58, 1.08, 13.05, 4.14, 1.0111),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (0.0, 2.099e-05, -1.023e-08, -4.469e-10, 5.242e-12, -2.257e-14),
    16: (0.0, -0.006147, -0.0007521, 1.299e-05, -8.256e-06, 0.0),
    17: (0.0, -0.004454, -0.0006724, 3.996e-05, 0.0, 0.0),
    18: (0.0, -0.001158, 3.294e-05, -4.467e-06, 0.0, 0.0),
    19: (0.0, -0.00111, 2.548e-05, -3.541e-06, 1.106e-08, 0.0),
}  # fmt: skip


def rows(d4, d10, d17, d19, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (15.623, 0.7, 1.92286),  # 1
        (13.481, 0.01, 1.514),
        (13.481, 3.9, 1.496997),
        (-111.308, d4, None),
        (-119.829, 0.7, 1.903658),  # 5
        (6.002, 2.96, None),
        (-23.074, 0.55, 1.516798),
        (7.351, 0.01, 1.514),
        (7.351, 1.77, 1.92286),
        (28.344, d10, None),  # 10
        (INF, 0.5, None),
        (3.98, 4.11, 1.516798),
        (-10.0, 0.01, 1.514),
        (-10.0, 0.5, 1.805181),
        (25.752, 0.53, None),  # 15
        (7.854, 1.03, 1.903658),
        (7.493, d17, None),
        (59.997, 1.36, 1.496997),
        (-21.451, d19, None),
        (INF, 1.5, 1.5168),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8599492B2/example-1")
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
