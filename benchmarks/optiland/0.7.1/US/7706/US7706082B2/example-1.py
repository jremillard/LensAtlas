"""Zoom lens, 9 elements, 6.19 to 59.17 mm, f/3.4 to 5.98. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9

POSITIONS = {  # entrance pupil diameter, d3, d8, d14, d16
    1: (1.82059, 0.42, 15.15, 3.19, 5.56),
    2: (2.56, 5.59, 11.65, 9.94, 4.35),
    3: (4.15584, 10.65, 8.85, 13.35, 4.23),
    4: (6.32904, 14.99, 5.53, 17.77, 4.01),
    5: (9.89465, 18.51, 1.79, 20.34, 3.31),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 5.6639e-06, 2.45442e-09, -5.20696e-11, 0.0),
    4: (0.0, -5.97566e-05, 1.06956e-06, 7.25717e-08, -1.2815e-09),
    5: (0.872, 0.000138127, 8.41991e-06, -1.79172e-07, 1.55041e-08),
    8: (0.0, -0.000434213, -5.44693e-06, 1.98968e-07, -7.67121e-09),
    10: (0.0, -0.000541691, 8.07223e-06, -8.66528e-07, 3.04638e-07),
    11: (0.0, 0.000694786, 3.34028e-05, -1.71747e-06, 5.44508e-07),
    16: (0.0, 3.01173e-05, -7.6111e-06, 3.34259e-07, -4.98513e-09),
}  # fmt: skip


def rows(d3, d8, d14, d16):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (34.512, 0.8, 1.92286),  # 1
        (22.705, 2.85, 1.7725),
        (-92.631, d3, None),
        (-65.74, 0.8, 1.83481),
        (9.778, 1.44, None),  # 5
        (75.378, 1.96, 1.94595),
        (-17.222, 0.8, 1.83481),
        (21.226, d8, None),
        (INF, 0.3, None),
        (5.101, 2.31, 1.497),  # 10
        (-20.661, 0.1, None),
        (6.489, 1.51, 1.7725),
        (7.268, 0.8, 2.00068),
        (3.697, d14, None),
        (41.6, 2.32, 1.7433),  # 15
        (-18.336, d16, None),
        (INF, 0.4, 1.54771),
        (INF, 0.5, None),
        (INF, 0.5, 1.51633),
        (INF, 0.4, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US7706082B2/example-1")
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
# From surface 16, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[15:-1])
lens = build(table, epd=epd, angle=35.765)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
# From surface 16, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[15:-1])
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
# From surface 16, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[15:-1])
epd, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_4"] = focal_length(lens)
epd, *spaces = POSITIONS[5]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_5"] = focal_length(lens)
print(json.dumps(out))
