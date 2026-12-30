"""Zoom lens, 11 elements, 4.77 to 18.81 mm, f/1.86 to 4.28. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.24  # no value depends on it

POSITIONS = {  # d8, d11, d19
    1: (13.4, 9.22, 11.48),
    2: (12.35, 2.11, 19.64),
    3: (1.59, 0.63, 31.89),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (0.0, -4.71946e-05, -5.9491e-07, 3.15429e-09, -2.94864e-10),
    14: (0.0, -1.40642e-05, 6.52379e-07, -4.60192e-08, 3.18797e-10),
    18: (0.0, -0.000307501, 5.74877e-07, -3.64648e-08, -6.56242e-09),
    19: (0.0, 0.000337333, 3.5279e-06, -1.00775e-07, -5.00773e-09),
}  # fmt: skip


def rows(d8, d11, d19):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (36.756, 1.7, 1.6968),  # 1
        (15.125, 6.94, None),
        (40.147, 1.3, 1.6968),
        (14.976, 5.15, None),
        (-505.394, 0.9, 1.59522),  # 5
        (25.274, 0.99, None),
        (20.849, 1.44, 1.95906),
        (36.871, d8, None),
        (-13.931, 1.0, 1.89286),
        (-12.807, 0.45, 1.6968),  # 10
        (-150.001, d11, None),
        (INF, 0.1, None),
        (9.866, 2.73, 1.58313),
        (70.012, 0.52, None),
        (10.411, 2.87, 1.497),  # 15
        (-118.079, 0.45, 1.90366),
        (13.626, 2.03, None),
        (8.67, 3.36, 1.4971),
        (-62.272, d19, None),
        (-8.755, 0.6, 1.85478),  # 20
        (-10.75, 0.68, None),
        (INF, 2.0, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10197778B2/data-5")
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
# From surface 21, the last one with power.
out["bf_1"] = focus(lens) + sum(thickness for _, thickness, _ in table[20:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 21, the last one with power.
out["bf_2"] = focus(lens) + sum(thickness for _, thickness, _ in table[20:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 21, the last one with power.
out["bf_3"] = focus(lens) + sum(thickness for _, thickness, _ in table[20:-1])
print(json.dumps(out))
