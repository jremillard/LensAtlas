"""Zoom lens, 9 elements, 5.06 to 24.29 mm, f/3.12 to 4.94. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.25  # no value depends on it

POSITIONS = {  # d4, d10, d16, d18
    1: (0.72, 10.77, 2.77, 2.85),
    2: (4.78, 3.71, 8.47, 3.06),
    3: (13.23, 0.66, 10.05, 2.96),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, 0.00020279, -6.36728e-06, 1.1532e-07, -8.37226e-10),
    6: (0.0, 8.20642e-05, 2.47151e-05, -1.53936e-06, 2.64133e-08),
    10: (6.008, -0.0002069, -2.13247e-06, 1.58746e-08, 0.0),
    12: (0.0, -0.000921086, -6.31048e-06, -1.81135e-06, 2.67397e-07),
    13: (0.0, 0.000487773, 3.10768e-06, -2.75976e-06, 3.94656e-07),
    17: (0.0, 2.23802e-05, 1.07437e-05, -3.48358e-07, 5.42112e-09),
}  # fmt: skip


def rows(d4, d10, d16, d18):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (23.739, 0.81, 1.94595),  # 1
        (16.355, 0.21, None),
        (18.106, 3.01, 1.883),
        (846.562, d4, None),
        (-52.113, 0.82, 1.883),  # 5
        (6.19, 2.65, None),
        (-235.098, 1.86, 1.94595),
        (-15.562, 0.09, None),
        (-14.315, 0.8, 1.883),
        (-41.886, d10, None),  # 10
        (INF, 0.1, None),
        (5.555, 2.7, 1.58913),
        (-10.974, 0.1, None),
        (5.438, 1.38, 1.59201),
        (13.503, 0.8, 2.00069),  # 15
        (3.433, d16, None),
        (18.727, 2.07, 1.7433),
        (-29.343, d18, None),
        (INF, 0.4, 1.54771),
        (INF, 0.5, None),  # 20
        (INF, 0.5, 1.51633),
        (INF, 0.37, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7477457B2/example-6")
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
