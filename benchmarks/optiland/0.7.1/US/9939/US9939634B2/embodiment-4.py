"""Zoom lens, 13 elements, 3.7 to 211 mm, f/3.5 to 7.07. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.19  # no value depends on it

POSITIONS = {  # d5, d13, d14, d20, d22, d26
    1: (0.75, 31.5, 14.96, 2.62, 1.95, 9.08),
    2: (1.76, 12.39, 10.36, 3.17, 7.55, 13.16),
    3: (69.76, 1.0, 0.5, 8.9, 25.08, 8.95),
}

ASPHERES = {  # surface: K, A4, A6, A8
    15: (-0.663523, -7.0849e-05, -4.03698e-06, 1.25027e-08),
    16: (0.0, -6.30315e-05, -4.65521e-06, 5.44848e-08),
    19: (0.0, -0.000159928, 8.2088e-07, -1.06954e-07),
    20: (0.0, -0.000107073, 2.49004e-06, -2.2522e-07),
}  # fmt: skip


def rows(d5, d13, d14, d20, d22, d26):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (78.206, 1.45, 1.91082),  # 1
        (50.467, 6.25, 1.43875),
        (-399.632, 0.05, None),
        (47.286, 3.8, 1.497),
        (181.357, d5, None),  # 5
        (146.744, 0.75, 1.883),
        (8.429, 4.14, None),
        (81.073, 0.6, 2.001),
        (22.495, 1.65, None),
        (-53.291, 0.6, 1.883),  # 10
        (53.291, 0.1, None),
        (19.117, 2.25, 1.95906),
        (1012.136, d13, None),
        (INF, d14, None),
        (9.48, 2.9, 1.5316),  # 15
        (-51.494, 2.18, None),
        (33.436, 0.4, 1.6354),
        (8.679, 0.97, None),
        (21.478, 2.2, 1.5316),
        (-20.493, d20, None),  # 20
        (-40.801, 0.7, 1.5353),
        (27.732, d22, None),
        (24.471, 2.85, 1.5316),
        (-17.675, 0.7, None),
        (-17.443, 0.5, 1.6354),  # 25
        (-36.514, d26, None),
        (INF, 0.8, 1.51633),
        (INF, 0.5, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9939634B2/embodiment-4")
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
# From surface 26, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[25:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 26, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[25:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 26, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[25:-1])
print(json.dumps(out))
