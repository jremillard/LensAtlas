"""Zoom lens, 13 elements, 4.015 to 45.782 mm, f/1.84 to 2.83. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13

POSITIONS = {  # entrance pupil diameter, d5, d12, d17, d22
    1: (2.1878, 0.7, 31.027, 18.78297, 2.23403),
    2: (5.84141, 19.77901, 11.94178, 12.69713, 8.29987),
    3: (16.1739, 29.92741, 1.79959, 6.30809, 14.70891),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, -0.00042882, 7.7927e-06, -1.3054e-08),
    9: (0.0, -0.00060362, 8.9092e-06, -3.8039e-08),
    14: (0.0, -9.1865e-05, 1.0809e-07, 0.0),
    15: (0.0, 8.8658e-05, 0.0, 0.0),
    23: (0.0, -0.00049854, 0.0, 0.0),
    24: (0.0, -2.6516e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d12, d17, d22):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (64.1556, 1.2, 1.84666),  # 1
        (37.0904, 8.4716, 1.497),
        (-1162.2792, 0.15, None),
        (34.0187, 5.0784, 1.72916),
        (101.4155, d5, None),  # 5
        (297.4979, 1.1, 1.72916),
        (7.7542, 3.4141, None),
        (37.4496, 1.1, 1.53368),
        (18.3906, 2.1481, None),
        (-13.3282, 1.0, 1.59282),  # 10
        (39.537, 2.2, 1.94594),
        (-52.4756, d12, None),
        (INF, 0.7, None),
        (13.7419, 3.2, 1.53368),
        (-16.6667, 0.2, None),  # 15
        (646.8277, 0.7, 1.84666),
        (21.5938, d17, None),
        (21.0176, 3.4, 1.762),
        (-32.7582, 0.15, None),
        (15.6826, 3.9, 1.56883),  # 20
        (-15.6029, 0.7, 1.80518),
        (15.0481, d22, None),
        (593.473, 2.0, 1.53368),
        (-15.3902, 2.2, None),
        (INF, 1.0, 1.51633),  # 25
        (INF, 0.3, None),
        (INF, 0.7, 1.51633),
        (INF, 0.5213, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US8730587B2/example-2")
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
out["bf_1"] = focus(lens)
lens = build(table, epd=epd, angle=38.4)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
