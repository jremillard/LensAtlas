"""Zoom lens, 10 elements, 4.4 to 17.65 mm, f/1.87 to 2.72. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10

POSITIONS = {  # entrance pupil diameter, d3, d9, d17, d19, d23
    1: (2.34853, 0.50284, 18.04769, 3.76806, 2.6864, 0.59985),
    2: (3.16524, 3.52919, 11.16843, 4.21112, 4.02867, 0.599817),
    3: (4.4818, 8.27342, 5.73233, 5.45801, 5.71517, 0.599727),
    4: (6.48399, 14.70383, 2.28794, 8.27788, 6.84991, 0.599604),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -9.6035e-05, -2.5424e-06, 9.1134e-08, -3.7708e-09),
    11: (0.0, -0.00013533, 5.1224e-07, 0.0, 0.0),
    12: (0.0, 0.00018334, 7.9991e-07, 0.0, 0.0),
    18: (0.0, -2.7437e-05, 1.6751e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d9, d17, d19, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (35.2956, 0.8, 1.92286),  # 1
        (22.6544, 3.7, 1.882997),
        (190.7999, d3, None),
        (67.6303, 0.8, 1.8061),
        (6.3565, 4.7, None),  # 5
        (-13.5784, 0.5, 1.729157),
        (228.2242, 0.4, None),
        (27.0911, 1.9, 1.94595),
        (-95.0914, d9, None),
        (INF, 0.3, None),  # 10
        (8.4701, 2.6, 1.59201),
        (-25.7686, 0.2, None),
        (8.2954, 2.6, 1.754999),
        (-20.1046, 0.5, 1.90366),
        (5.5755, 1.5, None),  # 15
        (-1000.0, 1.4, 1.49782),
        (-12.9328, d17, None),
        (12.1411, 1.7, 1.59201),
        (40.9199, d19, None),
        (INF, 0.21, 1.51633),  # 20
        (INF, 0.6, None),
        (INF, 0.5, 1.51633),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US9329371B2/example-6")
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
lens = build(table, epd=epd, angle=44.5975)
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
epd, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
print(json.dumps(out))
