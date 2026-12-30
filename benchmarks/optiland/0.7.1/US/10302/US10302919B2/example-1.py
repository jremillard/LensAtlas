"""Wide angle lens for cameras without mirror, 15.5 mm, f/2.06, 110 degrees. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.77  # no value depends on it

POSITIONS = {  # object distance, d12, d23, d25
    1: (INF, 3.448, 15.6837, 1.0),
    2: (762.8, 3.15, 15.9816, 1.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-1.3707, -1.17922e-05, -2.42926e-08, 1.19122e-10, -4.63418e-13, 4.68088e-16),
    4: (-0.7465, -2.62577e-05, -1.64819e-07, 4.27783e-10, -2.38377e-12, 4.58404e-15),
    22: (0.1397, 2.80111e-05, 1.12817e-06, -9.53129e-09, 2.83332e-11, 0.0),
    23: (-7.2261, -3.98955e-05, 1.56517e-06, -1.18499e-08, 4.20888e-11, -6.3552e-14),
}  # fmt: skip


def rows(d12, d23, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (43.7777, 1.8, 1.72916),  # 1
        (18.7557, 5.6312, None),
        (25.0, 2.0, 1.8061),
        (12.8006, 3.4629, None),
        (35.2429, 1.5, 1.80518),  # 5
        (18.4938, 3.6876, None),
        (49.4811, 10.0, 1.91082),
        (-49.4811, 1.5, None),
        (-34.1159, 2.0, 1.497),
        (16.8442, 0.0, None),  # 10
        (16.8442, 7.5, 1.62004),
        (-36.4636, d12, None),
        (INF, 2.4344, None),
        (-64.3212, 2.0, 1.8061),
        (64.3212, 1.0, None),  # 15
        (18.1302, 1.5, 1.90366),
        (12.4289, 9.9, 1.497),
        (-12.4289, 1.5, 1.83481),
        (-26.3138, 0.15, None),
        (30.3336, 7.0, 1.497),  # 20
        (-24.3462, 10.5287, None),
        (-14.0614, 1.8, 1.58313),
        (-20.0, d23, None),
        (INF, 2.0, 1.5168),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10302919B2/example-1")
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["image_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_2"] = focus(lens)
out["ratio"] = None  # this program cannot calculate it
print(json.dumps(out))
