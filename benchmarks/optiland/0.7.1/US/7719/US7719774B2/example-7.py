"""Zoom lens, 9 elements, 6.61 to 44.53 mm, f/3.29 to 5.14. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.33  # no value depends on it

POSITIONS = {  # d3, d9, d15, d17
    1: (0.67, 13.82, 2.87, 5.24),
    2: (6.69, 8.27, 11.81, 3.77),
    3: (13.63, 1.67, 13.39, 3.22),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.3514e-05, -2.33435e-08, 1.23757e-10, -8.10882e-13),
    4: (0.0, 0.000130512, 1.47815e-06, -6.81221e-10, -2.70048e-10),
    5: (0.0, -0.000158194, 5.63542e-06, -1.07321e-07, 4.05133e-09),
    11: (0.0, -0.000853942, -6.82689e-06, -8.49045e-07, 2.14012e-07),
    12: (0.0, 0.000535563, 7.59298e-06, -6.23472e-07, 3.16243e-07),
    16: (0.0, 0.000305386, -6.20989e-06, -1.59636e-06, 5.53535e-08),
    17: (0.0, 0.000279885, -2.10615e-05, -1.0894e-06, 4.7248e-08),
}  # fmt: skip


def rows(d3, d9, d15, d17):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (24.029, 0.8, 1.92286),  # 1
        (16.721, 3.1, 1.6935),
        (-64.356, d3, None),
        (-19.034, 0.92, 1.883),
        (8.072, 1.0, None),  # 5
        (10.147, 2.0, 1.92286),
        (70.885, 0.48, None),
        (-35.556, 0.62, 1.8061),
        (26.083, d9, None),
        (INF, 0.14, None),  # 10
        (5.02, 2.2, 1.497),
        (-14.716, 0.1, None),
        (7.125, 1.95, 1.51633),
        (26.539, 0.69, 1.6668),
        (3.488, d15, None),  # 15
        (23.816, 1.94, 1.6935),
        (-27.84, d17, None),
        (INF, 0.4, 1.54771),
        (INF, 0.5, None),
        (INF, 0.5, 1.51633),  # 20
        (INF, 0.37, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7719774B2/example-7")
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
# From surface 17, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[16:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 17, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[16:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 17, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[16:-1])
print(json.dumps(out))
