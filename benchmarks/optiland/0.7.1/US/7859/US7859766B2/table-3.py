"""Zoom lens, 9 elements, 6.31 to 44.97 mm, f/2.69 to 6.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10

POSITIONS = {  # entrance pupil diameter, d3, d9, d17, d19
    1: (2.34572, 0.3, 15.31, 5.05, 5.68),
    2: (3.65421, 5.28, 8.59, 7.5, 6.77),
    3: (4.67036, 8.03, 5.84, 10.0, 7.11),
    4: (7.02058, 12.03, 1.93, 19.63, 5.74),
    5: (7.39638, 12.08, 0.85, 27.59, 4.03),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (-0.00072962, -0.000358262, -2.877e-06, -5.14369e-07),
    12: (-21.3283, 0.000128553, 1.02419e-05, 0.0),
}  # fmt: skip


def rows(d3, d9, d17, d19):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (21.017, 1.1, 1.84666),  # 1
        (14.047, 3.5, 1.7725),
        (96.418, d3, None),
        (28.407, 0.7, 1.883),
        (6.122, 3.2, None),  # 5
        (-62.491, 0.6, 1.7725),
        (14.195, 0.4, None),
        (10.646, 1.7, 1.92286),
        (30.111, d9, None),
        (INF, -0.5, None),  # 10
        (5.045, 2.25, 1.80447),
        (38.529, 0.2, None),
        (21.194, 0.5, 1.80809),
        (4.183, 0.6, None),
        (11.043, 1.3, 1.6968),  # 15
        (-67.906, 0.18, None),
        (INF, d17, None),
        (13.87, 1.6, 1.60311),
        (81.251, d19, None),
        (INF, 1.0, 1.51633),  # 20
        (INF, 0.5, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US7859766B2/table-3")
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
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
lens = build(table, epd=epd, angle=18.27)
out["ih_2"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
lens = build(table, epd=epd, angle=12.95)
out["ih_3"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
lens = build(table, epd=epd, angle=6.48)
out["ih_4"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[5]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_5"] = focal_length(lens)
out["bf_5"] = focus(lens)
lens = build(table, epd=epd, angle=4.92)
out["ih_5"] = chief_ray_height(lens)
print(json.dumps(out))
