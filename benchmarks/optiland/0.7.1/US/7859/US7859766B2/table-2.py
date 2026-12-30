"""Zoom lens, 9 elements, 6.7 to 35.6 mm, f/4.75 to 8.14. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10

POSITIONS = {  # entrance pupil diameter, d3, d9, d16, d18
    1: (1.41053, 0.4, 15.89, 5.58, 4.66),
    2: (1.85441, 2.64, 9.85, 5.75, 6.36),
    3: (2.56977, 6.34, 4.9, 7.29, 8.28),
    4: (3.34412, 10.01, 2.25, 10.32, 9.17),
    5: (4.37346, 14.29, 0.81, 18.02, 6.74),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (-0.583859, -0.000129515, -3.91259e-06, 5.76005e-08),
    12: (-29.4728, -0.000142203, 5.17729e-07, 2.36372e-07),
}  # fmt: skip


def rows(d3, d9, d16, d18):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (30.541, 0.8, 1.84666),  # 1
        (17.397, 2.9, 1.804),
        (14437.816, d3, None),
        (41.12, 0.7, 1.883),
        (6.544, 3.1, None),  # 5
        (-21.29, 0.5, 1.6968),
        (78.509, 0.4, None),
        (13.223, 1.4, 1.92286),
        (37.291, d9, None),
        (INF, -0.3, None),  # 10
        (6.192, 2.0, 1.58313),
        (-22.887, 0.2, None),
        (5.184, 1.4, 1.51742),
        (13.142, 0.5, 1.80518),
        (3.638, 0.5, None),  # 15
        (INF, d16, None),
        (13.389, 1.7, 1.6968),
        (103.159, d18, None),
        (INF, 1.0, 1.51633),
        (INF, 0.5, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US7859766B2/table-2")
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
lens = build(table, epd=epd, angle=21.82)
out["ih_2"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
lens = build(table, epd=epd, angle=14.07)
out["ih_3"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
lens = build(table, epd=epd, angle=9.67)
out["ih_4"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[5]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_5"] = focal_length(lens)
out["bf_5"] = focus(lens)
lens = build(table, epd=epd, angle=6.21)
out["ih_5"] = chief_ray_height(lens)
print(json.dumps(out))
