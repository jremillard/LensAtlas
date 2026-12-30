"""Zoom lens, 12 elements, 4.5 to 135 mm, f/3.43 to 10. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14

POSITIONS = {  # entrance pupil diameter, d5, d11, d18, d20, d23
    1: (1.31195, 0.78, 16.91, 0.27, 3.37, 8.14),
    2: (3.068, 11.0, 6.89, 10.52, 2.13, 10.78),
    3: (13.5, 25.56, 0.45, 24.3, 10.15, 0.99),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (0.59283, -0.000607357, 3.01234e-05, -8.11948e-06, 8.97946e-07),
    13: (0.0, 0.000236075, 4.87042e-05, -1.0279e-05, 1.1815e-06),
    17: (0.0, 0.00352407, 0.000170302, -5.34955e-06, 2.53149e-06),
    18: (-15.5415, 0.000877478, 0.000244808, -9.73989e-06, 2.8783e-06),
}  # fmt: skip


def rows(d5, d11, d18, d20, d23):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (37.822, 0.8, 2.005),  # 1
        (27.305, 3.2, 1.43875),
        (-220.194, 0.1, None),
        (26.741, 2.0, 1.713),
        (82.743, d5, None),  # 5
        (1721.19, 0.42, 1.883),
        (5.466, 2.72, None),
        (-17.118, 0.4, 1.804),
        (24.863, 0.1, None),
        (11.355, 1.29, 1.95906),  # 10
        (78.184, d11, None),
        (9.826, 1.3, 1.62263),
        (-15.564, 1.65, None),
        (INF, 0.75, None),
        (18.45, 0.5, 2.005),  # 15
        (8.761, 0.28, None),
        (-24.269, 1.2, 1.55332),
        (-10.419, d18, None),
        (-44.235, 0.4, 1.883),
        (69.553, d20, None),  # 20
        (19.603, 2.3, 1.7725),
        (-20.853, 0.5, 1.95906),
        (-27.059, d23, None),
        (INF, 0.8, 1.51633),
        (INF, 1.33, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US9453990B2/example-3")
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
lens = build(table, epd=epd, angle=14.18)
out["ih_2"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
lens = build(table, epd=epd, angle=1.64)
out["ih_3"] = chief_ray_height(lens)
print(json.dumps(out))
