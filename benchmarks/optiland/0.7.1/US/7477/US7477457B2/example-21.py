"""Zoom lens, 9 elements, 5.06 to 24.29 mm, f/3.08 to 5.05. Optiland 0.7.1.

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
    1: (0.74, 11.11, 2.72, 2.6),
    2: (0.99, 3.28, 9.93, 2.99),
    3: (13.33, 0.91, 10.06, 2.99),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -8.01634e-06, 1.74636e-05, -9.27328e-07, 8.36328e-09),
    10: (335.081, -0.000297735, 3.50224e-06, -1.54842e-07, 0.0),
    12: (0.0, -0.000917134, 1.14404e-05, -5.40338e-06, 5.59156e-07),
    13: (0.0, 0.000420917, 2.06348e-05, -7.89133e-06, 8.16743e-07),
    17: (0.0, 4.79555e-05, 7.02757e-06, -2.32832e-07, 3.8742e-09),
}  # fmt: skip


def rows(d4, d10, d16, d18):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (21.541, 0.81, 1.94595),  # 1
        (15.611, 0.24, None),
        (15.754, 3.0, 1.83481),
        (86.752, d4, None),
        (689.472, 0.82, 1.883),  # 5
        (5.858, 2.64, None),
        (187.16, 1.74, 2.10227),
        (-20.892, 0.11, None),
        (-17.292, 0.8, 1.883),
        (-218.644, d10, None),  # 10
        (INF, 0.1, None),
        (5.786, 2.7, 1.58913),
        (-10.671, 0.1, None),
        (5.093, 1.45, 1.59201),
        (13.011, 0.8, 2.00069),  # 15
        (3.389, d16, None),
        (26.835, 2.07, 1.7433),
        (-20.472, d18, None),
        (INF, 0.4, 1.54771),
        (INF, 0.5, None),  # 20
        (INF, 0.5, 1.51633),
        (INF, 0.35, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7477457B2/example-21")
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
