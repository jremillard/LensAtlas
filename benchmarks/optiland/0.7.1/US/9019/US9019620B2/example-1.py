"""Zoom lens, 17 elements, 11.201 to 22.496 mm, f/3.58 to 4.61. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.56  # no value depends on it

POSITIONS = {  # d8, d21, d23, d27
    1: (27.863, 1.5, 5.527, 14.780035),
    2: (11.857, 2.706, 4.32, 18.758915),
    3: (3.92, 3.708, 3.318, 22.701862),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 9.169e-05, -3.2158e-07, -2.3699e-10, 5.1922e-12, -1.0388e-14),
    4: (0.0, 7.7431e-05, -4.8973e-08, -6.466e-09, 4.0731e-11, -9.3837e-14),
    20: (0.0, -9.8383e-05, -1.6125e-06, 2.6597e-08, -8.9345e-10, 0.0),
    21: (0.0, 2.647e-05, -1.5598e-06, 1.7659e-08, -5.7028e-10, 0.0),
}  # fmt: skip


def rows(d8, d21, d23, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (56.924, 2.3, 1.83481),  # 1
        (17.71, 5.487, None),
        (34.394, 1.7, 1.8061),
        (15.731, 9.026, None),
        (22.325, 9.744, 1.64769),  # 5
        (-23.228, 0.01, 1.514),
        (-23.228, 1.3, 1.7725),
        (44.093, d8, None),
        (INF, 2.27, None),
        (20.881, 3.792, 1.71736),  # 10
        (-11.26, 0.01, 1.514),
        (-11.26, 0.6, 1.83481),
        (122.631, 1.063, None),
        (27.41, 3.163, 1.497),
        (-14.907, 0.978, None),  # 15
        (-13.79, 0.6, 1.74077),
        (14.948, 0.01, 1.514),
        (14.948, 3.046, 1.59282),
        (-38.631, 0.85, None),
        (24.676, 4.46, 1.58913),  # 20
        (-15.118, d21, None),
        (47.667, 0.7, 1.7495),
        (12.602, d23, None),
        (46.578, 4.813, 1.78472),
        (-9.457, 0.01, 1.514),  # 25
        (-9.457, 0.9, 1.91082),
        (40.891, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9019620B2/example-1")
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
