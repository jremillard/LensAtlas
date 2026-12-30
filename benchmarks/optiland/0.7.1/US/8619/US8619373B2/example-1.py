"""Zoom lens, 15 elements, 10.51 to 107.09 mm, f/3.41 to 5.92. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14

POSITIONS = {  # entrance pupil diameter, d5, d13, d21, d28, d34
    1: (3.08211, 1.3, 23.2, 2.9, 10.9749, 0.49993),
    2: (5.90132, 15.9163, 11.5316, 1.8152, 23.5797, 0.500002),
    3: (12.5, 32.2603, 5.5576, 1.3998, 34.5074, 0.500134),
    4: (18.0895, 37.7051, 2.8, 1.3, 37.9749, 0.500148),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0421, -2.9241e-05, -5.0127e-07, 8.6241e-09, -1.7709e-10),
    21: (10.0, -4.3022e-05, -9.3099e-07, 1.0189e-08, -7.0307e-11),
    23: (10.0, 0.00021147, 1.2036e-06, -1.5877e-08, 2.137e-10),
}  # fmt: skip


def rows(d5, d13, d21, d28, d34):
    """Surfaces 1 to 34: radius, thickness, index."""
    return [
        (61.1581, 1.2, 1.84666),  # 1
        (40.062, 5.6, 1.497),
        (423.5882, 0.5, None),
        (46.1934, 3.35, 1.6779),
        (182.2832, d5, None),  # 5
        (61.2018, 1.2, 1.80139),
        (9.3577, 4.6, None),
        (-27.3674, 0.85, 1.788),
        (41.1686, 0.3, None),
        (22.0377, 3.15, 1.8081),  # 10
        (-32.191, 0.65, None),
        (-19.7165, 0.85, 1.755),
        (-407.6339, d13, None),
        (INF, 0.5, None),
        (14.8924, 2.6, 1.603),  # 15
        (-40.4513, 0.1, None),
        (17.4716, 3.45, 1.497),
        (-21.2482, 1.45, 1.883),
        (39.7309, 1.75, None),
        (-17.0463, 1.0, 1.80139),  # 20
        (-51.3354, d21, None),
        (18.236, 4.0, 1.61881),
        (-34.0096, 0.6, None),
        (48.8072, 3.0, 1.603),
        (-12.3504, 1.2, 1.755),  # 25
        (13.7843, 2.0, None),
        (16.925, 2.85, 1.5168),
        (-87.6437, d28, None),
        (INF, 1.0, 1.5168),
        (INF, 1.5, None),  # 30
        (INF, 1.87, 1.5168),
        (INF, 0.4, None),
        (INF, 0.7, 1.5168),
        (INF, d34, None),  # 34
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US8619373B2/example-1")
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
# From surface 28, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[27:-1])
lens = build(table, epd=epd, angle=40.37)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
# From surface 28, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[27:-1])
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
# From surface 28, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[27:-1])
epd, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_4"] = focal_length(lens)
# From surface 28, the last one with power, with the plates as thickness / index.
out["bf_4"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[27:-1])
print(json.dumps(out))
