"""Zoom lens, 7 elements, 25.8 to 97 mm, f/4.6 to 9.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7

POSITIONS = {  # entrance pupil diameter, d4, d7, d13, d15
    1: (5.6087, 0.50481, 1.47742, 9.6682, 5.24358),
    2: (7.57576, 6.54922, 6.36732, 4.70712, 20.03919),
    3: (10.2105, 13.59051, 10.52597, 1.41972, 46.3799),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (-0.1264, 0.0001393, 8.821e-08, 4.3852e-09, 2.0624e-10),
    14: (-1.2746, 3.1937e-05, 3.9147e-07, -1.7833e-08, 6.3622e-11),
}  # fmt: skip


def rows(d4, d7, d13, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (-26.9886, 1.5, 1.84666),  # 1
        (-79.3757, 0.2764, None),
        (95.4591, 2.506, 1.48749),
        (-33.7409, d4, None),
        (13.1491, 1.992, 1.71736),  # 5
        (20.7672, 4.807, None),
        (INF, d7, None),
        (-10.6979, 1.2731, 1.80518),
        (-17.4594, 0.3457, None),
        (32.4289, 1.9994, 1.53172),  # 10
        (-59.7777, 0.7706, None),
        (121.1517, 3.0524, 1.51633),
        (-13.2184, d13, None),
        (-9.7829, 1.5, 1.6968),
        (282.8806, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US6014265A/embodiment-10")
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
lens = build(table, epd=epd, angle=33.41)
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
