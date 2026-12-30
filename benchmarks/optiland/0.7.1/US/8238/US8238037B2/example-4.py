"""Zoom lens, 10 elements, 5.15 to 25.3 mm, f/2.88 to 5.14. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.26  # no value depends on it

POSITIONS = {  # d3, d11, d18, d20
    1: (0.54, 14.0, 5.1, 3.32),
    2: (9.67, 2.07, 10.71, 6.38),
    3: (16.72, 0.78, 18.05, 2.75),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (-2.39986, 0.000741739, 1.38513e-05, 2.0876e-06, -3.31775e-08),
    13: (-75.9546, 0.00039986, 3.09417e-05, 1.68894e-06, 0.0),
}  # fmt: skip


def rows(d3, d11, d18, d20):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (25.484, 1.1, 1.84666),  # 1
        (17.456, 3.7, 1.7725),
        (94.999, d3, None),
        (23.36, 0.8, 1.883),
        (7.975, 2.0, None),  # 5
        (29.815, 0.8, 1.883),
        (7.279, 2.5, None),
        (-36.049, 0.8, 1.70154),
        (43.357, 0.58, None),
        (14.511, 1.6, 1.92286),  # 10
        (110.9, d11, None),
        (8.082, 2.0, 1.58313),
        (-34.575, 2.01, None),
        (INF, 1.67, None),
        (-13.537, 0.6, 1.84666),  # 15
        (11.671, 0.1, None),
        (22.475, 1.8, 1.804),
        (-8.649, d18, None),
        (10.694, 1.31, 1.51742),
        (22.25, d20, None),  # 20
        (INF, 1.94, 1.51633),
        (INF, 2.0, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8238037B2/example-4")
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
# From surface 20, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[19:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 20, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[19:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 20, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[19:-1])
print(json.dumps(out))
