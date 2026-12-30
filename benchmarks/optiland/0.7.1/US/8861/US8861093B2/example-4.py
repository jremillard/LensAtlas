"""Zoom lens, 6 elements, 5.16 to 27.83 mm, f/3.5 to 7.1. Optiland 0.7.1.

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
    2: (6.38, 9.41, 2.54),
    3: (0.61, 24.99, 2.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 0.000142472, 5.97863e-06, -2.37081e-07, 3.47991e-09, -2.25759e-11),
    2: (-0.70307, 0.000189888, 2.35345e-05, -1.02266e-06, 3.01242e-08, -4.31911e-10),
    5: (0.746357, -0.000634087, 5.47762e-05, -1.0491e-05, -8.70046e-08, 0.0),
    6: (20903.8, -0.00013872, -2.32421e-05, -4.01514e-06, 0.0, 0.0),
    7: (-1.1161, 0.000289608, -0.000116973, 9.31385e-06, 0.0, 0.0),
    11: (-417.513, 0.00025423, -2.03919e-05, 2.16527e-07, 0.0, 0.0),
    12: (4.15534, -9.99102e-05, -4.64186e-06, -5.65051e-08, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (-48.511, 0.7, 1.88202),  # 1
        (8.016, 0.98, None),
        (10.412, 1.45, 2.14352),
        (18.94, d4, None),
        (6.663, 1.26, 1.85135),  # 5
        (-480.964, 0.1, None),
        (6.245, 1.3, 1.85135),
        (-29.629, 0.4, 1.84666),
        (3.771, 1.05, None),
        (INF, d10, None),  # 10
        (45.533, 1.25, 1.88202),
        (-28.426, d12, None),
        (INF, 1.2, 1.51633),
        (INF, 0.78, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8861093B2/example-4")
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
