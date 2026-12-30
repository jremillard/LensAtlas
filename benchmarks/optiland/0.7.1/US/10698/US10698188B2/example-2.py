"""Zoom lens, 13 elements, 28.1 to 81.2 mm, f/3.6 to 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12

POSITIONS = {  # entrance pupil diameter, d3, d9, d20, d24
    1: (7.80556, 3.0, 15.82, 10.03, 16.37),
    2: (8.5, 5.28, 9.46, 5.3, 29.76),
    3: (13.5333, 34.73, 1.2, 3.92, 42.12),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -7.19631e-07, -7.19631e-09, -3.84239e-11, -5.62787e-14),
    13: (0.0, -3.82892e-05, 2.39543e-08, -4.31977e-09, 5.50769e-11),
    22: (0.0, 1.98292e-06, -5.9906e-08, 5.18983e-10, -1.30187e-12),
}  # fmt: skip


def rows(d3, d9, d20, d24):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (49.8244, 2.0, 1.80518),  # 1
        (35.6484, 9.11, 1.63854),
        (181.0912, d3, None),
        (95.5564, 1.5, 1.804),
        (14.4419, 8.8, None),  # 5
        (-104.0414, 1.0, 1.6968),
        (31.0596, 0.1, None),
        (22.6472, 4.0, 1.7552),
        (210.8334, d9, None),
        (23.4456, 3.0, 1.618),  # 10
        (-658.7055, 4.96, None),
        (INF, 0.5, None),
        (145.1295, 4.0, 1.61881),
        (-13.9631, 1.0, 1.7552),
        (-29.2259, 2.0, None),  # 15
        (-65.0, 2.8, 1.7552),
        (-13.1839, 1.0, 1.6727),
        (39.0356, 2.0, None),
        (-298.7544, 2.0, 1.51823),
        (-27.2336, d20, None),  # 20
        (-250.0, 4.0, 1.58913),
        (-31.3591, 3.7, None),
        (-21.5784, 2.2, 1.58913),
        (-1521.852, d24, None),
        (INF, 2.0, 1.5168),  # 25
        (INF, 0.1, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US10698188B2/example-2")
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
lens = build(table, epd=epd, angle=39.3)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
