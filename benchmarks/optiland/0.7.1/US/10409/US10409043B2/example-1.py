"""Zoom lens, 16 elements, 9.3 to 29.1 mm, f/1.8 to 2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13

POSITIONS = {  # entrance pupil diameter, d3, d12, d25, d27
    1: (5.16667, 1.2, 21.4, 5.2, 9.8),
    2: (7.64, 13.4, 5.4, 8.94, 15.0),
    3: (10.0345, 23.6, 1.5, 16.23, 14.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 4.41073e-05, -1.57931e-07, 4.69697e-10, -7.44801e-13),
    12: (0.0, -1.2035e-05, -8.15569e-08, 3.91594e-10, -3.58987e-12),
    14: (0.0, -3.13883e-06, -1.57686e-08, -1.08799e-09, 0.0),
    15: (0.0, 5.6346e-05, 4.7052e-09, 0.0, 0.0),
    22: (0.0, -1.4139e-05, -4.37524e-07, 0.0, 0.0),
    23: (0.0, -5.50201e-07, -4.06545e-07, -1.23018e-09, 1.33941e-11),
    26: (0.0, 4.04787e-06, -4.49391e-08, 2.9765e-10, 0.0),
}  # fmt: skip


def rows(d3, d12, d25, d27):
    """Surfaces 1 to 33: radius, thickness, index."""
    return [
        (52.52, 1.6, 1.94595),  # 1
        (38.097, 6.31, 1.804),
        (299.948, d3, None),
        (4632.762, 0.2, 1.56093),
        (105.387, 1.51, 1.883),  # 5
        (11.7, 6.42, None),
        (-78.778, 4.04, 1.72916),
        (44.775, 3.44, 1.84666),
        (-31.132, 1.04, None),
        (-18.713, 2.38, 1.69895),  # 10
        (-13.113, 0.9, 1.85135),
        (-35.882, d12, None),
        (INF, 0.8, None),
        (21.574, 3.26, 1.55332),
        (-59.84, 0.3, None),  # 15
        (35.781, 4.78, 1.84666),
        (-14.139, 0.8, 1.72825),
        (24.505, 2.16, None),
        (-28.756, 1.5, 1.80809),
        (24.289, 4.3, 1.49782),  # 20
        (-14.921, 0.5, None),
        (24.289, 2.68, 1.4971),
        (-70.0, 1.5, None),
        (34.328, 0.8, 1.49782),
        (16.185, d25, None),  # 25
        (28.15, 2.21, 1.4971),
        (254.991, d27, None),
        (INF, 0.5, 1.5168),
        (INF, 1.11, None),
        (INF, 1.59, 1.5168),  # 30
        (INF, 0.3, None),
        (INF, 0.7, 1.5168),
        (INF, 0.7, None),  # 33
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US10409043B2/example-1")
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
lens = build(table, epd=epd, angle=42.55)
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
