"""Zoom lens, 6 elements, 7.51 to 21.6 mm, f/3.51 to 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.38  # no value depends on it

POSITIONS = {  # d3, d9, d11
    1: (16.39, 3.07, 3.0),
    2: (7.2, 4.78, 4.25),
    3: (2.45, 5.36, 8.34),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -0.000178784, 2.76422e-05, -7.00116e-07, 3.93777e-09),
    3: (0.0, -0.000224857, 3.8295e-05, -1.19949e-06, 9.01148e-09),
    5: (-1.167, 0.00165148, 4.20736e-05, 1.26868e-06, 2.41296e-08),
    8: (13.113, 0.00446574, 0.000154812, 7.84953e-05, 6.83402e-06),
    10: (0.0, 0.000852136, 2.46109e-05, -1.66769e-06, 5.32946e-07),
}  # fmt: skip


def rows(d3, d9, d11):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (-17.195, 0.7, 1.90366),  # 1
        (15.385, 1.59, 1.94595),
        (100.0, d3, None),
        (INF, -0.4, None),
        (4.27, 2.05, 1.8061),  # 5
        (8.64, 0.7, 1.84666),
        (3.448, 2.05, 1.58313),
        (10.474, 0.64, None),
        (INF, d9, None),
        (-21.866, 1.4, 1.497),  # 10
        (-39.724, d11, None),
        (INF, 0.5, 1.51633),
        (INF, 0.5, None),
        (INF, 0.5, 1.51633),
        (INF, 0.4, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7646547B2/example-8")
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
# From surface 11, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[10:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 11, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[10:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 11, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[10:-1])
print(json.dumps(out))
