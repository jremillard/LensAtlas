"""Zoom lens, 10 elements, 28.8 to 54.3 mm, f/4.1 to 5.77. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d15, d25
    1: (24.105, 8.545, 1.999374),
    2: (11.294, 16.053, 1.949497),
    3: (2.0, 26.472, 1.749309),
}


def rows(d6, d15, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (43.616, 1.4, 1.67003),  # 1
        (16.0, 6.1, None),
        (-89.833, 1.2, 1.744),
        (90.321, 1.1, None),
        (29.006, 3.2, 1.70055),  # 5
        (125.79, d6, None),
        (INF, 1.0, None),
        (32.893, 2.4, 1.691),
        (-68.245, 0.15, None),
        (16.011, 3.5, 1.6228),  # 10
        (34.207, 2.3, None),
        (-108.225, 4.0, 1.80518),
        (15.185, 2.1, None),
        (161.817, 2.0, 1.6398),
        (-25.266, d15, None),  # 15
        (44.996, 4.154, 1.62396),
        (-129.963, 1.607, None),
        (413.44, 1.0, 1.85),
        (64.99, 2.981, None),
        (-119.252, 1.0, 1.84666),  # 20
        (92.55, 1.626, None),
        (INF, 3.5, 1.5168),
        (INF, 0.5, None),
        (INF, 15.0, 1.5168),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6249383B1/embodiment-3")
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
