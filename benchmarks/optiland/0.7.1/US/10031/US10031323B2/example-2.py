"""Zoom lens, 14 elements, 17.94 to 84.48 mm, f/2.94 to 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 22
EPD = 0.9  # no value depends on it

POSITIONS = {  # d5, d13, d22, d25, d27
    1: (0.58, 16.03, 2.62, 11.61, 13.186011),
    2: (9.85, 6.07, 8.68, 5.39, 24.975448),
    3: (19.17, 1.28, 14.2, 2.39, 30.256829),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (0.845178, -5.64142e-06, 7.45369e-08, -1.38336e-09, 1.23619e-11),
    14: (-0.101557, -7.76908e-07, -6.5427e-08, -1.9514e-10, 0.0),
    19: (0.664216, 5.15408e-05, 2.33791e-07, -9.76227e-10, 1.37768e-11),
    26: (0.0, -2.46987e-05, -5.66166e-09, 1.77393e-10, -5.99554e-13),
}  # fmt: skip


def rows(d5, d13, d22, d25, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (84.913, 2.0, 1.94595),  # 1
        (51.982, 6.37, 1.6968),
        (254.162, 0.15, None),
        (35.333, 5.08, 1.6968),
        (129.758, d5, None),  # 5
        (67.698, 1.16, 1.883),
        (12.426, 5.75, None),
        (-30.195, 1.16, 1.883),
        (41.751, 0.14, None),
        (27.001, 3.17, 1.94595),  # 10
        (-60.641, 2.89, None),
        (-20.826, 0.93, 1.854),
        (-65.343, d13, None),
        (21.18, 3.89, 1.6968),
        (97.48, 0.12, None),  # 15
        (19.716, 7.15, 1.59282),
        (-49.409, 0.12, None),
        (84.086, 0.7, 1.84666),
        (16.576, 0.12, None),
        (16.15, 3.91, 1.48749),  # 20
        (-167.499, 1.16, None),
        (INF, d22, None),
        (1436.281, 0.7, 1.6968),
        (17.737, 2.15, 1.84666),
        (23.319, d25, None),  # 25
        (19.197, 4.5, 1.48749),
        (68.425, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10031323B2/example-2")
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
