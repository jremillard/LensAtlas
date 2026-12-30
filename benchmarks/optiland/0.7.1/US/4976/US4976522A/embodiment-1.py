"""Endoscope objective with two focal lengths, 1 and 1.453 mm, field 97.5 to 62.3 degrees. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.05  # no value depends on it

POSITIONS = {  # d3, d13
    1: (1.339, 1.193),
    2: (0.37, 2.161),
}


def rows(d3, d13):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (INF, 0.5, 1.883),  # 1
        (1.1434, 1.7933, None),
        (INF, d3, None),
        (4.9449, 0.8, 1.51633),
        (-4.4637, 0.1, None),  # 5
        (9.7306, 0.65, 1.51633),
        (-8.3496, 0.1, None),
        (8.0402, 1.5, 1.51633),
        (-2.0253, 0.5, 1.84666),
        (-3.7518, 0.1, None),  # 10
        (4.0828, 1.8, 1.51633),
        (-1.7, 0.5, 1.84666),
        (-9.0079, d13, None),
        (INF, 0.0, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4976522A/embodiment-1")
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
out["image_height_1"] = None  # this program cannot calculate it
out["image_height_2"] = None  # this program cannot calculate it
print(json.dumps(out))
