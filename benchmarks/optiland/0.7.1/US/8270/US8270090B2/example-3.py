"""Zoom lens, 12 elements, 5.07 to 18 mm, f/3.53 to 5.21. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 0.25  # no value depends on it

POSITIONS = {  # d7, d12, d15, d18
    1: (0.5, 11.26, 5.47, 1.51),
    2: (6.77, 4.99, 3.96, 3.02),
    3: (11.26, 0.5, 2.05, 4.94),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -8.29849e-05, -1.93306e-06, 5.63887e-08, -1.39775e-09),
    6: (0.0, -8.73969e-05, -1.70221e-06, 0.0, 0.0),
    7: (0.0, -4.13394e-05, -1.68314e-06, 4.71082e-08, -1.12461e-09),
    13: (0.0, -0.000108552, -3.35378e-05, 7.17538e-06, -2.36057e-07),
    14: (0.0, 0.000175203, -4.32494e-05, 1.01632e-05, -3.8516e-07),
    16: (0.0, -0.000574224, -3.74061e-05, 5.26027e-06, -2.88272e-07),
}  # fmt: skip


def rows(d7, d12, d15, d18):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (48.023, 0.8, 2.00069),  # 1
        (9.552, 2.17, None),
        (INF, 8.2, 1.92286),
        (INF, 0.3, None),
        (16.345, 2.76, 1.76802),  # 5
        (-20.808, 0.5, 1.80486),
        (-20.448, d7, None),
        (102.127, 0.5, 1.883),
        (7.539, 1.29, None),
        (-17.549, 0.45, 1.883),  # 10
        (9.328, 1.04, 1.92286),
        (12057.593, d12, None),
        (7.713, 1.53, 1.61881),
        (-1869.515, 1.0, None),
        (INF, d15, None),  # 15
        (7.54, 2.31, 1.59201),
        (-8.718, 0.54, 1.92286),
        (-12.573, d18, None),
        (-23.438, 0.5, 2.0033),
        (4.331, 2.05, 1.497),  # 20
        (10.416, 0.89, None),
        (13.89, 1.8, 1.84666),
        (-965.211, 4.15, None),
        (INF, 0.5, 1.5168),
        (INF, 0.5, None),  # 25
        (INF, 0.5, 1.5168),
        (INF, 0.37, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8270090B2/example-3")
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
# From surface 23, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[22:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 23, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[22:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 23, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[22:-1])
print(json.dumps(out))
