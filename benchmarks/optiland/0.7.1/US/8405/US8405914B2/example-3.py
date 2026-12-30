"""Zoom lens, 10 elements, 6.84 to 19.52 mm, f/4.01 to 5.61. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12

POSITIONS = {  # entrance pupil diameter, d6, d11, d14, d19, d21, d23
    1: (1.70574, 0.5, 4.931, 4.64, 4.003, 4.356, 0.613051),
    2: (2.49458, 2.484, 2.947, 2.894, 3.58, 6.525, 0.591321),
    3: (3.4795, 4.035, 1.397, 0.5, 2.0, 10.5, 0.618361),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -9.60158e-05, 1.72395e-06, -1.13804e-07, 2.0199e-09),
    6: (0.0, 0.000161581, 2.84909e-06, -2.2254e-07, 4.75485e-09),
    13: (0.0, 0.000778907, -3.78182e-05, 1.78935e-05, -1.64883e-06),
    14: (0.0, 0.000968317, -5.32543e-05, 2.27607e-05, -1.86224e-06),
    15: (0.0, -0.000262866, -5.04618e-06, -1.28224e-07, 1.55e-07),
    16: (0.0, 0.00042461, 4.38495e-05, -1.32002e-05, 1.35719e-06),
    20: (0.0, 0.000997729, 0.000143661, -2.00891e-05, 1.70862e-06),
    21: (0.0, 0.00118287, 0.00018481, -2.59074e-05, 2.48461e-06),
}  # fmt: skip


def rows(d6, d11, d14, d19, d21, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (-31.051, 0.6, 1.94595),  # 1
        (38.191, 0.57, None),
        (INF, 7.25, 1.84666),
        (INF, 0.2, None),
        (11.772, 2.68, 1.80139),  # 5
        (-15.869, d6, None),
        (-17.08, 0.5, 1.90366),
        (9.873, 0.75, None),
        (-16.08, 0.5, 1.72916),
        (5.89, 1.21, 1.94595),  # 10
        (19.71, d11, None),
        (INF, 0.94, None),
        (12.112, 1.28, 1.6935),
        (103.878, d14, None),
        (7.244, 2.79, 1.58332),  # 15
        (-20.372, 0.66, None),
        (153.686, 0.55, 1.90366),
        (5.506, 1.85, 1.497),
        (-8.596, d19, None),
        (-143.316, 1.67, 1.53048),  # 20
        (11.262, d21, None),
        (INF, 1.2, 1.51633),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US8405914B2/example-3")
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
# From surface 21, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[20:-1])
lens = build(table, epd=epd, angle=29.7)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
