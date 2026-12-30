"""Zoom lens, 11 elements, 4.37 to 5.95 mm, f/3.4 to 3.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12

POSITIONS = {  # entrance pupil diameter, d5, d11, d18, d20, d22
    1: (1.28529, 0.8, 17.08, 5.66, 1.1, 2.72053),
    2: (1.96675, 5.19, 7.98, 8.26, 2.29, 2.72099),
    3: (6.16872, 25.68, 0.97, 18.35, 0.64, 2.72046),
    4: (3.59922, 17.73, 3.86, 15.41, 0.85, 2.73365),
    5: (1.65278, 2.39, 10.58, 6.37, 2.23, 2.71232),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (-1465.74, 8.10927e-05, -1.0307e-06, 4.68e-09, 0.0),
    7: (-0.721778, 9.68862e-05, 9.30949e-06, -7.11366e-08, 0.0),
    13: (2.92555, -0.000737954, -2.56766e-05, 2.18221e-06, -2.66664e-07),
    19: (5.79008, -0.000256772, 4.16766e-06, -1.99073e-07, 0.0),
}  # fmt: skip


def rows(d5, d11, d18, d20, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (35.154, 1.2, 1.80518),  # 1
        (23.91, 4.6, 1.48749),
        (104.921, 0.2, None),
        (28.022, 3.0, 1.6968),
        (66.714, d5, None),  # 5
        (141.854, 1.1, 1.8596),
        (5.066, 4.36, None),
        (-11.688, 0.8, 1.6968),
        (-36.194, 0.2, None),
        (28.062, 1.8, 1.92286),  # 10
        (-55.338, d11, None),
        (INF, -0.2, None),
        (8.903, 2.5, 1.6854),
        (-41.123, 3.02, None),
        (23.473, 0.76, 1.92286),  # 15
        (6.94, 0.5, None),
        (12.648, 1.7, 1.6968),
        (-32.555, d18, None),
        (16.307, 2.2, 1.6854),
        (-44.972, d20, None),  # 20
        (-91.464, 0.6, 1.6968),
        (92.915, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US7782543B2/example-6")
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
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
lens = build(table, epd=epd, angle=26.73)
out["ih_2"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
lens = build(table, epd=epd, angle=6.3)
out["ih_3"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_4"] = focal_length(lens)
lens = build(table, epd=epd, angle=11.83)
out["ih_4"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[5]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_5"] = focal_length(lens)
lens = build(table, epd=epd, angle=33.06)
out["ih_5"] = chief_ray_height(lens)
print(json.dumps(out))
