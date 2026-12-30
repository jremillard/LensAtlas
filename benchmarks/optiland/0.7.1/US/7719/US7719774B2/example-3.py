"""Zoom lens, 9 elements, 6.62 to 44.49 mm, f/3.29 to 5.03. Optiland 0.7.1.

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
    1: (0.68, 13.8, 2.86, 5.29),
    2: (6.67, 8.3, 11.83, 3.8),
    3: (13.55, 1.67, 13.19, 3.25),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.4006e-05, -2.13786e-08, 6.13713e-11, -3.87157e-13),
    4: (0.0, 0.000138945, 2.77606e-06, -2.502e-08, -1.2431e-10),
    5: (0.0, -0.000209641, 6.71803e-06, -4.86344e-08, 3.00306e-09),
    11: (0.0, -0.000897936, -1.06205e-05, -1.06557e-06, 1.81692e-07),
    12: (0.0, 0.000500236, 3.01203e-06, -8.96053e-07, 2.69843e-07),
    16: (0.0, 0.000300774, -5.89899e-06, -1.66604e-06, 5.94373e-08),
    17: (0.0, 0.000280909, -2.09921e-05, -1.17115e-06, 5.19021e-08),
}  # fmt: skip


def rows(d3, d9, d15, d17):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (24.013, 0.8, 1.92286),  # 1
        (16.672, 3.11, 1.6935),
        (-62.378, d3, None),
        (-17.392, 0.9, 1.83481),
        (8.527, 0.99, None),  # 5
        (11.789, 1.92, 1.92286),
        (776.551, 0.44, None),
        (-24.913, 0.65, 1.883),
        (33.289, d9, None),
        (INF, 0.14, None),  # 10
        (5.015, 2.2, 1.497),
        (-14.334, 0.1, None),
        (7.242, 1.95, 1.51633),
        (26.272, 0.69, 1.6668),
        (3.492, d15, None),  # 15
        (22.562, 1.95, 1.6935),
        (-28.859, d17, None),
        (INF, 0.4, 1.54771),
        (INF, 0.5, None),
        (INF, 0.5, 1.51633),  # 20
        (INF, 0.37, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7719774B2/example-3")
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
