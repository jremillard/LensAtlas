"""Zoom lens, 5 elements, 4.326 to 16.77 mm, f/2.605 to 5.433. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.22  # no value depends on it

POSITIONS = {  # d4, d8, d13
    1: (1.0, 13.9, 2.92),
    2: (5.143, 5.212, 7.465),
    3: (1.0, 1.934, 14.886),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.3232422, 0.0002378219, -9.47964e-07, 1.503126e-08, -1.653783e-10, 0.0, 0.0, 0.0),
    2: (-0.05487345, 5.057938e-05, 1.609065e-06, -1.757842e-08, -1.203175e-10, -2.064675e-12, -1.617405e-14, 0.0),
    5: (-1.85, -0.001260197, -5.691917e-05, -4.67993e-06, 1.61075e-07, 2.28449e-08, -2.748551e-10, 0.0),
    6: (0.5, -0.001864404, -0.0001171388, 9.509283e-07, 4.363748e-07, 0.0, 0.0, 0.0),
    10: (-0.7513911, 0.001037444, -1.231682e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (-0.2611095, 0.0, -4.218384e-06, -6.239724e-07, -4.182303e-08, 0.0, 0.0, 0.0),
    12: (-1.4, 5.532891e-05, -1.923531e-05, -4.376703e-06, -1.011446e-06, 0.0, 0.0, 0.0),
    13: (0.9478743, 0.001695413, 0.0002328653, -9.189209e-06, -2.252695e-06, -5.441142e-08, -2.072506e-08, 4.98829e-09),
}  # fmt: skip


def rows(d4, d8, d13):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (22.894, 0.9, 1.5247),  # 1
        (9.756, 5.0, None),
        (INF, 11.0, 1.713),
        (INF, d4, None),
        (11.39, 1.26, 1.6142),  # 5
        (150.296, 0.585, None),
        (-7.726, 0.612, 1.618),
        (16.195, d8, None),
        (INF, 0.14, None),
        (3.534, 2.21, 1.497),  # 10
        (-13.825, 0.07, None),
        (7.89, 0.72, 1.6142),
        (3.867, d13, None),
        (INF, 0.3, 1.51633),
        (INF, 6.5844, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8760769B2/example-1")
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
