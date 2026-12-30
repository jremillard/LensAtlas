"""Zoom lens, 11 elements, 2.54 to 77.1 mm, f/1.85 to 4.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.13  # no value depends on it

POSITIONS = {  # d5, d11, d12, d18, d21
    1: (0.72, 25.92, 11.61, 5.1, 4.77),
    2: (15.48, 11.17, 1.7, 8.31, 11.48),
    3: (25.31, 1.33, 2.28, 11.46, 7.75),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (13.0811, -0.000287533, 2.81606e-06, -1.78421e-08, -4.34438e-09),
    13: (1.1283, 0.000111109, -1.78002e-06, -6.37095e-08, 0.0),
    14: (22567.5, 0.00042065, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d12, d18, d21):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (62.047, 1.1, 1.85478),  # 1
        (23.495, 3.92, 1.59522),
        (-553.96, 0.13, None),
        (25.026, 2.3, 1.883),
        (87.199, d5, None),  # 5
        (402.012, 0.45, 2.001),
        (5.166, 2.85, None),
        (-9.28, 0.6, 1.85135),
        (34.473, 0.12, None),
        (23.9, 1.88, 1.95906),  # 10
        (-15.756, d11, None),
        (INF, d12, None),
        (18.235, 1.75, 1.6935),
        (811.352, 0.37, None),
        (11.492, 4.6, 1.43875),  # 15
        (-10.29, 0.34, None),
        (28.318, 0.6, 1.91082),
        (7.835, d18, None),
        (11.999, 4.97, 1.497),
        (-11.462, 0.6, 1.85478),  # 20
        (-20.034, d21, None),
        (INF, 1.78, 1.51633),
        (INF, 1.28, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9291803B2/table-4")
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
