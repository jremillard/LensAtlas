"""Zoom lens, 7 elements, 8.1 to 23.32 mm, f/1.86 to 3.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.41  # no value depends on it

POSITIONS = {  # d2, d8, d12, d14
    1: (20.69, 3.59, 1.26, 3.39),
    2: (9.75, 6.22, 5.55, 1.39),
    3: (6.43, 17.41, 4.68, 0.04),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.518, 4.88141e-05, -3.21382e-08, 0.0, 4.02767e-12),
    2: (-2.161, 6.44536e-05, -2.46896e-07, 7.75334e-09, 0.0),
    3: (-0.175, -1.92171e-05, -3.8973e-07, -1.82966e-08, 1.26317e-10),
    4: (-17.775, -1.94577e-05, -2.58431e-07, -1.15784e-08, 1.32488e-10),
    5: (0.036, -2.54431e-05, -5.5873e-07, -5.36386e-10, -6.90965e-12),
    11: (-11.838, -0.000137364, -4.56316e-06, -3.54608e-08, 0.0),
    12: (-0.837, -5.64622e-05, -6.19494e-06, 3.58402e-08, -1.10103e-09),
    13: (-2.908, -0.000986766, 3.81895e-05, 0.0, 0.0),
    14: (0.0, 0.0, 3.39609e-05, 5.27968e-08, 0.0),
}  # fmt: skip


def rows(d2, d8, d12, d14):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (-22.274, 0.9, 1.43875),  # 1
        (15.613, d2, None),
        (14.914, 2.05, 1.7432),
        (-36.211, 0.1, None),
        (6.74, 2.89, 1.883),  # 5
        (30.586, 0.5, 2.00069),
        (4.878, 1.72, None),
        (INF, d8, None),
        (-8.33, 0.8, 1.94595),
        (-14.723, 0.18, None),  # 10
        (60.339, 2.55, 1.883),
        (-11.469, d12, None),
        (-11.106, 1.0, 1.52542),
        (-7.881, d14, None),
        (INF, 0.74, 1.54771),  # 15
        (INF, 0.5, None),
        (INF, 0.5, 1.51633),
        (INF, 0.4, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7808721B2/example-7")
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
