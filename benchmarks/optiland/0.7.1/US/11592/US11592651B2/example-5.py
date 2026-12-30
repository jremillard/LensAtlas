"""Zoom lens, 11 elements, 14.42 to 29.1 mm, f/4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14

POSITIONS = {  # entrance pupil diameter, d8, d14, d18, d21
    1: (3.51707, 27.41, 7.612, 4.0, 21.167635),
    2: (4.87805, 13.108, 6.891, 4.721, 28.041613),
    3: (7.09756, 1.5, 5.627, 5.985, 38.587799),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-1.0, 1.38355e-06, 2.0762e-08, -1.89816e-10, 5.02341e-13, 0.0),
    4: (-1.0, 3.59847e-05, 2.0888e-08, 4.4628e-10, -1.0058e-12, 1.4206e-17),
    18: (-1.0, 2.70717e-05, 3.79198e-08, 3.60945e-10, 1.44176e-12, 0.0),
    21: (-1.0, 1.19458e-05, 6.17241e-08, -3.96485e-10, 3.16643e-13, 0.0),
}  # fmt: skip


def rows(d8, d14, d18, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (93.2124, 1.847, 1.6937),  # 1
        (13.5224, 5.931, None),
        (29.8996, 2.955, 1.76546),
        (20.2015, 9.371, None),
        (-56.7035, 1.847, 1.74397),  # 5
        (78.5454, 0.1, None),
        (38.6421, 8.0, 1.69256),
        (-69.1127, d8, None),
        (20.0487, 3.0, 1.49782),
        (72.6287, 0.1, None),  # 10
        (27.6135, 1.5, 1.74397),
        (10.8471, 5.5, 1.52004),
        (593.2004, 2.0, None),
        (INF, d14, None),
        (25.2391, 6.0, 1.49782),  # 15
        (-20.0028, 0.1, None),
        (-35.4088, 2.0, 1.85135),
        (-716.0618, d18, None),
        (-69.1806, 2.0, 1.74319),
        (16.9912, 9.0, 1.5168),  # 20
        (-50.416, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US11592651B2/example-5")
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
lens = build(table, epd=epd, angle=58.12)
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
