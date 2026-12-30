"""Zoom lens, 10 elements, 4.4 to 26.5 mm, f/2.38 to 4.64. Optiland 0.7.1.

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
    1: (1.85089, 0.5, 16.01226, 4.46719, 3.87917, 0.600119),
    2: (2.50859, 3.14652, 9.79785, 6.57931, 4.9366, 0.600153),
    3: (3.56589, 8.0861, 5.31731, 9.88487, 6.65675, 0.600214),
    4: (5.70695, 16.69326, 2.35001, 21.33489, 4.98046, 0.600414),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, -0.00017393, 2.2003e-06, -3.0346e-07),
    11: (0.0, -0.00022262, 0.0, 0.0),
    12: (0.0, 0.00022223, 8.3601e-07, 0.0),
    18: (0.0, 2.1399e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d9, d17, d19, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (39.9123, 0.8, 1.92286),  # 1
        (23.0576, 3.2196, 1.882997),
        (4052.2893, d3, None),
        (76.7137, 0.8, 1.8061),
        (5.5125, 4.0878, None),  # 5
        (-12.7616, 0.4, 1.754998),
        (112.2377, 0.2, None),
        (19.5926, 1.5432, 1.945944),
        (-148.8716, d9, None),
        (INF, 0.3, None),  # 10
        (7.2972, 2.0489, 1.6935),
        (-29.3123, 0.2, None),
        (10.7162, 2.1519, 1.49782),
        (-21.7754, 0.4288, 1.903658),
        (6.3577, 0.9862, None),  # 15
        (71.0409, 1.4296, 1.49782),
        (-9.4623, d17, None),
        (13.32, 1.6353, 1.592014),
        (40.0, d19, None),
        (INF, 0.21, 1.51633),  # 20
        (INF, 0.6, None),
        (INF, 0.5, 1.51633),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US9329371B2/example-3")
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
lens = build(table, epd=epd, angle=44.2967)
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
