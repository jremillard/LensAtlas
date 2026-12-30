"""Zoom lens, 12 elements, 12.4 to 35.71 mm, f/1.8 to 2.42. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11

POSITIONS = {  # entrance pupil diameter, d3, d7, d10, d18, d22
    1: (6.88889, 0.5, 4.8, 11.93, 7.1, 0.5),
    2: (9.52727, 8.21, 6.33, 4.88, 4.7, 7.86),
    3: (14.7562, 12.96, 4.8, 0.85, 1.0, 20.57),
}

ASPHERES = {  # surface: K, A4, A6, A8
    4: (0.0, 2.21273e-05, -2.85973e-08, 1.08543e-11),
    5: (0.0, -6.17294e-06, 8.78619e-08, 0.0),
    8: (0.0, 7.7479e-06, 3.81038e-08, 0.0),
    12: (0.0, -9.99971e-06, 6.1821e-09, 5.25518e-11),
    13: (0.0, 2.65402e-05, -2.45205e-08, 0.0),
    17: (0.0, -4.85902e-05, -2.59755e-07, 0.0),
    18: (0.0, 8.54609e-05, -2.67967e-07, 4.65433e-09),
    22: (0.0, -2.71331e-05, 1.85901e-08, 0.0),
}  # fmt: skip


def rows(d3, d7, d10, d18, d22):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (38.618, 1.2, 1.92286),  # 1
        (29.205, 6.45, 1.72916),
        (205.845, d3, None),
        (-778.609, 0.7, 1.85135),
        (13.624, 5.55, None),  # 5
        (52.0, 1.8, 1.94595),
        (107.069, d7, None),
        (-15.232, 0.7, 1.7432),
        (-339.259, 1.68, 1.92286),
        (-32.126, d10, None),  # 10
        (INF, 1.2, None),
        (16.916, 6.63, 1.7432),
        (-70.558, 3.78, None),
        (31.517, 5.73, 1.61772),
        (-13.89, 0.7, 1.92286),  # 15
        (47.878, 1.13, None),
        (63.683, 5.3, 1.53071),
        (-17.946, d18, None),
        (-69.75, 3.01, 1.92286),
        (-21.079, 1.48, None),  # 20
        (-18.252, 0.8, 1.85135),
        (183.245, d22, None),
        (INF, 4.0, 1.51633),
        (INF, 1.0, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US9588324B2/example-17")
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
lens = build(table, epd=epd, angle=45.89)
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
