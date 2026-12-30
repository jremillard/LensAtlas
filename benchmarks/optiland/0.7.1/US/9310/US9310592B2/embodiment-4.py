"""Zoom lens, 27 elements, 17.5 to 118.91 mm, f/2.8 to 3.36. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 34

POSITIONS = {  # entrance pupil diameter, d18, d26, d29, d33
    1: (6.25, 2.02, 47.42, 6.67, 10.01),
    2: (17.9785, 41.12, 12.01, 8.61, 4.37),
    3: (35.3899, 59.95, 4.49, 0.81, 0.87),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (3.94774, 1.63648e-07, -8.59936e-12, -2.11218e-15, -7.22054e-19, -4.44198e-22),
    8: (-3.4347, 2.38022e-07, -2.7991e-11, 2.48574e-14, -2.40771e-17, 6.24794e-21),
}  # fmt: skip


def rows(d18, d26, d29, d33):
    """Surfaces 1 to 48: radius, thickness, index."""
    return [
        (163.934, 2.8, 1.7725),  # 1
        (44.357, 35.43, None),
        (-74.618, 2.2, 1.7725),
        (887.034, 0.2, None),
        (165.38, 5.49, 1.95906),  # 5
        (2707.548, 2.0, None),
        (189.079, 11.31, 1.60311),
        (-130.305, 5.65, None),
        (-313.808, 7.59, 1.497),
        (-94.201, 2.0, 1.84666),  # 10
        (-128.244, 0.2, None),
        (103.683, 2.0, 1.84666),
        (57.648, 14.41, 1.43875),
        (25974.572, 0.2, None),
        (357.371, 8.06, 1.497),  # 15
        (-132.098, 0.2, None),
        (115.35, 6.58, 1.7725),
        (2477.781, d18, None),
        (47.911, 1.2, 2.001),
        (23.02, 6.4, None),  # 20
        (-77.738, 0.9, 1.72916),
        (48.075, 1.65, None),
        (38.03, 5.86, 1.78472),
        (-53.202, 0.7, None),
        (-39.87, 0.9, 1.83481),  # 25
        (850.377, d26, None),
        (-31.703, 0.9, 1.72916),
        (141.854, 2.45, 1.92286),
        (-468.181, d29, None),
        (3711.178, 4.89, 1.6968),  # 30
        (-58.164, 0.15, None),
        (249.761, 4.03, 1.58913),
        (-119.29, d33, None),
        (INF, 1.46, None),
        (344.213, 5.92, 1.48749),  # 35
        (-40.823, 1.2, 2.00069),
        (-89.075, 0.42, None),
        (45.95, 5.17, 1.58913),
        (396.671, 30.97, None),
        (69.997, 0.8, 2.00069),  # 40
        (24.686, 5.55, 1.48749),
        (-83.696, 2.37, None),
        (25.291, 4.43, 1.92286),
        (-288.786, 0.8, 2.001),
        (25.778, 2.41, None),  # 45
        (46.632, 4.26, 1.497),
        (-38.567, 0.8, 2.001),
        (-928.49, 46.01, None),  # 48
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US9310592B2/embodiment-4")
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
lens = build(table, epd=epd, angle=40.22)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
lens = build(table, epd=epd, angle=16.44)
out["ih_2"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
lens = build(table, epd=epd, angle=7.09)
out["ih_3"] = chief_ray_height(lens)
print(json.dumps(out))
