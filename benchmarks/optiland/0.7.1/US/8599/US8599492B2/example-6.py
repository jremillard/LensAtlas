"""Zoom lens, 10 elements, 4.6 to 43.7 mm, f/3.49 to 5.84. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.23  # no value depends on it

POSITIONS = {  # d6, d12, d19, d21, d23
    1: (0.62, 14.82, 2.48, 3.43, 0.989807),
    2: (8.8, 4.36, 2.39, 8.53, 0.954704),
    3: (20.38, 1.1, 12.03, 2.98, 0.893464),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, 8.279e-06, 1.099e-09, -2.208e-11, -9.045e-14, 3.623e-14),
    18: (0.0, -0.006186, -0.0008029, 1.253e-05, -7.88e-06, 0.0),
    19: (0.0, -0.003875, -0.0007285, 5.481e-05, 0.0, 0.0),
    20: (0.0, -0.001085, 6.086e-05, -6.334e-06, 0.0, 0.0),
    21: (0.0, -0.00115, 4.809e-05, -6.239e-06, 5.859e-08, 0.0),
}  # fmt: skip


def rows(d6, d12, d19, d21, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (29.388, 0.7, 1.903658),  # 1
        (18.168, 0.01, None),
        (18.168, 2.25, 1.496997),
        (31.85, 0.2, None),
        (19.24, 3.61, 1.589129),  # 5
        (-163.925, d6, None),
        (-102.448, 0.7, 1.903658),
        (5.929, 2.56, None),
        (-313.703, 0.55, 1.516798),
        (6.265, 0.01, None),  # 10
        (6.265, 1.81, 1.92286),
        (17.66, d12, None),
        (INF, 0.5, None),
        (3.959, 3.41, 1.589129),
        (-35.162, 0.01, None),  # 15
        (-35.162, 0.5, 1.92286),
        (13.074, 0.7, None),
        (7.035, 1.0, 1.903658),
        (6.661, d19, None),
        (19.907, 1.49, 1.496997),  # 20
        (-51.994, d21, None),
        (INF, 1.5, 1.5168),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8599492B2/example-6")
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
