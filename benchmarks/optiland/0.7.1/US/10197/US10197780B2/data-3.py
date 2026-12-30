"""Zoom lens, 18 elements, 10.5 to 136.46 mm, f/2.87 to 4.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16

POSITIONS = {  # entrance pupil diameter, d7, d9, d15, d16, d25, d28
    1: (3.65854, 1.23, 2.37, 34.45, 9.61, 5.52, 14.57),
    2: (11.2878, 23.6, 0.8, 13.66, 3.05, 15.91, 10.75),
    3: (29.6652, 33.19, 3.59, 1.28, 1.59, 13.6, 14.52),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, 1.79074e-05, -2.25311e-07, 2.23331e-09),
    11: (0.0, -1.85202e-05, -2.9724e-07, 3.55529e-09),
    17: (0.0, -9.85475e-06, -3.15564e-08, 7.7726e-11),
    18: (0.0, 1.69516e-05, -3.61467e-08, 1.94911e-10),
}  # fmt: skip


def rows(d7, d9, d15, d16, d25, d28):
    """Surfaces 1 to 35: radius, thickness, index."""
    return [
        (134.393, 1.73, 1.9165),  # 1
        (41.368, 7.67, 1.43875),
        (-395.541, 0.15, None),
        (71.513, 3.2, 1.43875),
        (463.188, 0.13, None),  # 5
        (43.012, 4.95, 1.76385),
        (1399.112, d7, None),
        (-123.122, 0.86, 1.755),
        (25.247, d9, None),
        (-48.716, 0.95, 2.001),  # 10
        (17.846, 3.24, None),
        (-22.718, 0.8, 1.43875),
        (77.024, 1.28, None),
        (59.449, 2.38, 1.92286),
        (-45.673, d15, None),  # 15
        (INF, d16, None),
        (17.355, 4.47, 1.58313),
        (-252.397, 4.15, None),
        (7766.941, 0.7, 1.834),
        (19.536, 0.44, None),  # 20
        (26.557, 3.38, 1.43875),
        (-29.192, 0.8, None),
        (20.147, 0.58, 1.95375),
        (14.447, 3.52, 1.48749),
        (-91.245, d25, None),  # 25
        (-123.808, 2.51, 1.84666),
        (-13.574, 0.58, 1.7859),
        (23.406, d28, None),
        (32.598, 5.9, 1.48749),
        (-15.682, 0.77, 2.00069),  # 30
        (-49.686, 0.17, None),
        (38.063, 4.46, 1.48749),
        (-27.437, 10.16, None),
        (INF, 2.0, 1.51633),
        (INF, 3.95, None),  # 35
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US10197780B2/data-3")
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
# From surface 33, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[32:-1])
lens = build(table, epd=epd, angle=35.4)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
# From surface 33, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[32:-1])
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
# From surface 33, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[32:-1])
print(json.dumps(out))
