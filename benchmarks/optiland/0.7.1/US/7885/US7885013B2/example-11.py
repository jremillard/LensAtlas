"""Zoom lens, 9 elements, 5.1 to 49.16 mm, f/3.21 to 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.25  # no value depends on it

POSITIONS = {  # d3, d8, d14, d17
    1: (0.18, 16.12, 2.71, 4.21),
    2: (3.4, 12.18, 8.0, 3.45),
    3: (8.39, 8.48, 11.47, 3.82),
    4: (12.86, 5.59, 14.8, 3.48),
    5: (16.21, 1.72, 16.62, 3.21),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 9.42966e-06, -1.39631e-09, -1.8325e-10, 1.0925e-12),
    4: (0.0, 1.82511e-05, 1.01175e-07, -2.98947e-09, 0.0),
    5: (0.42, 5.25802e-05, 6.14527e-06, -3.73155e-07, 9.45056e-09),
    8: (0.0, -0.000362054, 1.24874e-07, -1.06766e-07, -2.94196e-09),
    10: (0.0, -0.000573729, -4.44838e-06, -2.33375e-06, 1.73331e-07),
    11: (0.0, 0.000393312, 3.45965e-06, -3.57062e-06, 3.52884e-07),
    15: (0.0, 4.5165e-05, -3.0579e-06, 0.0, 0.0),
    16: (0.0, 0.000102788, -5.60166e-06, 5.10869e-08, 0.0),
}  # fmt: skip


def rows(d3, d8, d14, d17):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (23.15, 0.8, 2.10225),  # 1
        (18.554, 3.5, 1.6935),
        (-123.339, d3, None),
        (-90.927, 0.8, 1.83481),
        (7.048, 2.48, None),  # 5
        (-1266.286, 1.64, 2.10225),
        (-20.159, 0.8, 1.83481),
        (45.98, d8, None),
        (INF, 0.3, None),
        (5.509, 2.74, 1.6935),  # 10
        (-20.746, 0.02, None),
        (5.15, 1.46, 1.497),
        (21.65, 0.4, 2.0033),
        (3.456, d14, None),
        (46.848, 3.28, 1.76802),  # 15
        (-14.048, 0.0, None),
        (INF, d17, None),
        (INF, 0.4, 1.54771),
        (INF, 0.5, None),
        (INF, 0.5, 1.51633),  # 20
        (INF, 0.37, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7885013B2/example-11")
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
# From surface 16, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[15:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 16, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[15:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 16, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[15:-1])
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
# From surface 16, the last one with power, with the plates as thickness / index.
out["bf_4"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[15:-1])
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
# From surface 16, the last one with power, with the plates as thickness / index.
out["bf_5"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[15:-1])
print(json.dumps(out))
