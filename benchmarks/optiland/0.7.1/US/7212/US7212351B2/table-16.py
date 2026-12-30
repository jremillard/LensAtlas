"""Zoom lens, 6 elements, 6.421 to 18.472 mm, f/3.069 to 5.436. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.32  # no value depends on it

POSITIONS = {  # d4, d9, d11
    1: (10.672, 5.505, 1.936),
    2: (4.621, 5.064, 5.938),
    3: (0.61, 6.622, 9.405),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -0.0004994, -2.5928e-05, 1.7005e-06, -1.0924e-07),
    6: (0.0, -0.00029274, 9.8595e-06, 5.8581e-07, 0.0),
    9: (0.0, 0.0034083, 0.00031904, -3.6228e-05, 7.8849e-06),
    10: (-9.0, -0.00087688, 0.00012335, -3.0872e-05, 2.5343e-06),
}  # fmt: skip


def rows(d4, d9, d11):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (-33.263, 1.0, 1.883),  # 1
        (5.599, 1.045, None),
        (14.498, 1.9, 1.79491),
        (-33.379, d4, None),
        (INF, 0.0, None),  # 5
        (4.252, 2.3, 1.58913),
        (-11.529, 0.7, 1.90366),
        (19.276, 2.4, 1.497),
        (-17.629, d9, None),
        (-11.47, 1.0, 1.6935),  # 10
        (-27.549, d11, None),
        (INF, 0.86, 1.53996),
        (INF, 0.27, None),
        (INF, 0.5, 1.51633),
        (INF, 0.68, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7212351B2/table-16")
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
