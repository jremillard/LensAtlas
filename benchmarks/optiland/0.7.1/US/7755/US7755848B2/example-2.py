"""Zoom lens, 9 elements, 6.62 to 44.43 mm, f/3.3 to 5.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.33  # no value depends on it

POSITIONS = {  # d4, d10, d17, d19
    1: (0.65, 14.54, 2.92, 5.3),
    2: (7.25, 7.88, 8.74, 5.33),
    3: (13.64, 1.67, 13.42, 3.14),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 3.30421e-05, -3.16331e-08, -3.25e-10, 2.39929e-12),
    5: (0.0, 5.35538e-05, 4.60091e-06, -1.48875e-08, -4.13261e-10),
    6: (0.0, -0.000258349, 6.96644e-06, -4.05237e-08, 3.3209e-09),
    12: (0.0, -0.000790545, -1.03563e-05, -1.56201e-06, 1.92987e-07),
    13: (0.0, 0.000596245, 3.7274e-06, -1.23081e-06, 2.60366e-07),
    18: (0.0, 0.000126076, 1.48024e-05, -6.90546e-07, 1.20624e-08),
}  # fmt: skip


def rows(d4, d10, d17, d19):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (221.686, 0.8, 1.92286),  # 1
        (45.779, 0.1, None),
        (20.719, 3.15, 1.6935),
        (-37.693, d4, None),
        (-16.878, 0.8, 1.83481),  # 5
        (11.006, 0.87, None),
        (16.621, 2.01, 1.92286),
        (-38.98, 0.42, None),
        (-18.455, 0.79, 1.883),
        (30.191, d10, None),  # 10
        (INF, 0.14, None),
        (4.989, 2.2, 1.497),
        (-14.752, 0.1, None),
        (INF, 0.0, None),
        (6.955, 1.95, 1.51633),  # 15
        (28.287, 0.69, 1.6668),
        (3.379, d17, None),
        (36.911, 1.96, 1.6935),
        (-20.395, d19, None),
        (INF, 0.4, 1.54771),  # 20
        (INF, 0.5, None),
        (INF, 0.5, 1.51633),
        (INF, 0.37, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7755848B2/example-2")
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
# From surface 19, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[18:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 19, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[18:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 19, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[18:-1])
print(json.dumps(out))
