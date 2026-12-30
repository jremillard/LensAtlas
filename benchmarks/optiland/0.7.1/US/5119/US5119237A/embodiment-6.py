"""Zoom lens, 9 elements, 10.3 to 26.19 mm, f/2.3 to 2.66. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.52  # no value depends on it

POSITIONS = {  # d4, d9, d10, d18, d23
    1: (1.0, 8.934, 5.052, 1.0, 1.268544),
    2: (5.103, 4.831, 3.176, 2.876, 1.26827),
    3: (8.934, 1.0, 1.8, 4.252, 1.268532),
}


def rows(d4, d9, d10, d18, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (25.1679, 1.5, 1.84666),  # 1
        (13.695, 0.25, None),
        (14.8428, 4.4, 1.7859),
        (-104.4048, d4, None),
        (31.272, 0.9, 1.834),  # 5
        (8.1006, 2.11, None),
        (-8.4781, 0.8, 1.6223),
        (12.1584, 2.2, 1.84666),
        (-37.5548, d9, None),
        (INF, d10, None),  # 10
        (13.8345, 3.0, 1.8061),
        (-25.001, 0.33, None),
        (-14.3814, 6.0, 1.80518),
        (16.9003, 0.77, None),
        (182.2337, 2.7, 1.617),  # 15
        (-14.2223, 0.2, None),
        (20.1274, 3.0, 1.56873),
        (-37.0475, d18, None),
        (INF, 1.6, 1.51633),
        (INF, 4.4, 1.54771),  # 20
        (INF, 11.5, None),
        (INF, 0.6, 1.51633),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5119237A/embodiment-6")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
