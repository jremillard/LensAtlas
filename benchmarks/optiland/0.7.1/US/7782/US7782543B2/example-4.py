"""Zoom lens, 12 elements, 5.11 to 7.44 mm, f/3.39 to 3.89. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14

POSITIONS = {  # entrance pupil diameter, d5, d11, d18, d21
    1: (1.50737, 0.7, 13.83, 1.81, 2.53),
    2: (4.24893, 12.17, 2.31, 4.82, 8.57),
    3: (10.2432, 20.41, 0.51, 15.79, 1.55),
    4: (8.63561, 19.15, 0.5, 11.83, 4.94),
    5: (1.9126, 1.78, 8.32, 2.82, 4.73),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (-2607.99, 8.89173e-05, -1.21653e-06, 4.09157e-09, 0.0),
    7: (-0.660842, 0.00029879, 1.11252e-05, 1.10444e-07, 0.0),
    12: (3.13668, -0.000835642, -3.0892e-05, 1.76517e-06, -2.66664e-07),
    19: (5.3639, -0.000154107, 6.45448e-08, -9.79706e-08, 0.0),
}  # fmt: skip


def rows(d5, d11, d18, d21):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (47.493, 1.2, 1.84666),  # 1
        (24.37, 4.2, 1.48749),
        (-261.849, 0.2, None),
        (22.346, 2.8, 1.7725),
        (72.489, d5, None),  # 5
        (179.521, 1.2, 1.8596),
        (5.066, 3.6, None),
        (-10.829, 0.65, 1.58313),
        (102.21, 0.2, None),
        (18.849, 1.6, 1.92286),  # 10
        (-88.665, d11, None),
        (8.613, 2.0, 1.6854),
        (-88.984, 1.3, None),
        (INF, 1.9, None),
        (19.09, 0.7, 1.92286),  # 15
        (7.413, 0.5, None),
        (20.593, 1.6, 1.51742),
        (-20.593, d18, None),
        (16.542, 2.1, 1.6854),
        (-26.247, 0.65, 1.92286),  # 20
        (-66.702, d21, None),
        (-124.575, 1.3, 1.51633),
        (-54.482, 5.71, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US7782543B2/example-4")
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
lens = build(table, epd=epd, angle=11.07)
out["ih_2"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
lens = build(table, epd=epd, angle=4.21)
out["ih_3"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
lens = build(table, epd=epd, angle=5.31)
out["ih_4"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[5]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_5"] = focal_length(lens)
out["bf_5"] = focus(lens)
lens = build(table, epd=epd, angle=27.51)
out["ih_5"] = chief_ray_height(lens)
print(json.dumps(out))
