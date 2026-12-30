"""Zoom lens, 9 elements, 5.06 to 24.28 mm, f/3.23 to 5.07. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.25  # no value depends on it

POSITIONS = {  # d4, d9, d12, d15, d17
    1: (0.71, 10.96, 0.2, 2.75, 2.8),
    2: (5.09, 3.46, 0.57, 7.12, 2.94),
    3: (13.51, 0.85, 0.4, 9.46, 2.96),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, 0.00024165, -7.80486e-06, 1.53963e-07, -1.21087e-09),
    6: (0.0, 0.000185981, 2.55754e-05, -1.92596e-06, 3.81224e-08),
    9: (-4.077, -0.000333609, 6.19746e-06, -2.40693e-07, 4.21649e-10),
    11: (0.0, -0.0010064, 2.89626e-05, -5.10096e-06, 7.01287e-07),
    12: (0.0, 0.00069246, 4.80286e-05, -9.42465e-06, 1.22823e-06),
    16: (0.0, 3.67077e-05, 1.0776e-05, -3.84914e-07, 6.38037e-09),
}  # fmt: skip


def rows(d4, d9, d12, d15, d17):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (24.847, 0.8, 1.94595),  # 1
        (16.542, 0.29, None),
        (18.208, 3.02, 1.883),
        (3582.698, d4, None),
        (-43.179, 0.79, 1.8061),  # 5
        (5.891, 2.64, None),
        (-157590.062, 1.91, 1.94595),
        (-15.395, 0.67, 1.8061),
        (-175.34, d9, None),
        (INF, 0.1, None),  # 10
        (5.417, 2.7, 1.58913),
        (-10.144, d12, None),
        (5.942, 1.42, 1.59201),
        (24.078, 0.8, 2.00069),
        (3.618, d15, None),  # 15
        (17.723, 2.07, 1.7433),
        (-30.024, d17, None),
        (INF, 0.4, 1.54771),
        (INF, 0.5, None),
        (INF, 0.5, 1.51633),  # 20
        (INF, 0.36, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7477457B2/example-13")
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
