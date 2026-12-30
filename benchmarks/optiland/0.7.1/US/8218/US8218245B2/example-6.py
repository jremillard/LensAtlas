"""Zoom lens, 14 elements, 14.28 to 69.6 mm, f/3.57 to 5.71. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15

POSITIONS = {  # entrance pupil diameter, d5, d14, d20, d25
    1: (4.0, 0.41, 13.69, 5.99, 0.1),
    2: (5.03171, 6.74, 9.14, 4.23, 6.51),
    3: (6.41237, 13.97, 6.03, 2.15, 14.95),
    4: (8.89293, 26.22, 4.61, 0.97, 18.95),
    5: (12.1891, 34.23, 2.31, 0.35, 25.61),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (-98.366, 6.37486e-05, -3.48624e-07, 1.54178e-09, -3.77516e-12),
    21: (0.194, -3.04099e-05, -3.2043e-07, 3.56484e-09, -5.12651e-11),
    22: (-228.649, -5.28238e-05, 1.43724e-07, -2.84891e-09, 6.56621e-12),
    25: (-70.088, 7.71053e-06, 2.20903e-06, -1.38756e-08, 1.63404e-10),
}  # fmt: skip


def rows(d5, d14, d20, d25):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (87.147, 1.55, 1.84666),  # 1
        (56.997, 5.6, 1.497),
        (-349.532, 0.15, None),
        (37.139, 3.3, 1.58913),
        (67.345, d5, None),  # 5
        (82.089, 0.08, 1.5194),
        (48.072, 1.4, 1.883),
        (10.155, 5.64, None),
        (-27.77, 1.2, 1.618),
        (15.804, 0.1, None),  # 10
        (15.247, 4.4, 1.7552),
        (-54.632, 3.13, None),
        (-18.46, 1.4, 1.6968),
        (-29.236, d14, None),
        (INF, 0.9, None),  # 15
        (26.843, 2.75, 1.4965),
        (-166.37, 0.15, None),
        (16.735, 4.32, 1.51742),
        (-31.564, 1.0, 1.816),
        (19.818, d20, None),  # 20
        (12.969, 4.1, 1.4965),
        (-83.449, 0.3, None),
        (61.229, 1.1, 1.883),
        (15.215, 4.96, 1.4965),
        (-44.953, d25, None),  # 25
        (INF, 4.57, 1.51633),
        (INF, 31.02, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US8218245B2/example-6")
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
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
epd, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_1"] = focal_length(lens)
# From surface 25, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[24:-1])
lens = build(table, epd=epd, angle=39.145)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
# From surface 25, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[24:-1])
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
# From surface 25, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[24:-1])
epd, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_4"] = focal_length(lens)
# From surface 25, the last one with power, with the plates as thickness / index.
out["bf_4"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[24:-1])
epd, *spaces = POSITIONS[5]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_5"] = focal_length(lens)
# From surface 25, the last one with power, with the plates as thickness / index.
out["bf_5"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[24:-1])
print(json.dumps(out))
