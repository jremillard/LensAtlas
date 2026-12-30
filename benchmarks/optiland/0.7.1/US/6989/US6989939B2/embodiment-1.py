"""Zoom projector lens 15.3 to 18.2 mm F/2, embodiment 1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 0.77  # no value depends on it

POSITIONS = {  # d10, d17, d20, d24, d28
    1: (12.29, 1.0, 1.0, 2.15, 2.13),
    2: (4.55, 3.01, 7.55, 1.86, 1.6),
    3: (0.97, 4.08, 11.22, 1.21, 1.09),
}


def rows(d10, d17, d20, d24, d28):
    """Surfaces 1 to 33: radius, thickness, index."""
    return [
        (113.9, 3.811, 1.72),  # 1
        (-2324.594, 0.15, None),
        (51.859, 1.6, 1.6968),
        (23.124, 6.166, None),
        (2309.678, 1.6, 1.6968),  # 5
        (35.836, 6.493, None),
        (-36.287, 1.6, 1.6968),
        (107.216, 7.128, None),
        (-95.912, 4.56, 1.834),
        (-34.286, d10, None),  # 10
        (43.509, 5.088, 1.6398),
        (-1026.44, 22.982, None),
        (24.184, 1.7, 1.6516),
        (15.689, 20.56824, None),
        (INF, 4.33424, None),  # 15
        (75.917, 4.468, 1.51633),
        (-27.394, d17, None),
        (-52.882, 1.5, 1.834),
        (29.124, 5.708, 1.51823),
        (-29.134, d20, None),  # 20
        (-28.832, 1.6, 1.834),
        (53.636, 0.15, None),
        (43.349, 5.158, 1.80518),
        (-43.359, d24, None),
        (-72.144, 1.6, 1.80518),  # 25
        (24.55, 11.452, 1.60311),
        (-24.56, 1.6, 1.80518),
        (-41.022, d28, None),
        (73.69, 5.234, 1.84666),
        (-73.68, 1.0, None),  # 30
        (INF, 60.0, 1.744),
        (INF, 6.0, 1.51633),
        (INF, 10.16851, None),  # 33
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6989939B2/embodiment-1")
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
