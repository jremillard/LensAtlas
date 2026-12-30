"""Endoscope objective with two focal lengths, 1 and 1.312 mm, field 98.8 to 67.9 degrees. Optiland 0.7.1.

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

POSITIONS = {  # d3, d10
    1: (1.083, 2.223),
    2: (0.464, 2.843),
}


def rows(d3, d10):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (INF, 0.5, 1.883),  # 1
        (1.0452, 1.6861, None),
        (INF, d3, None),
        (7.9567, 0.65, 1.51633),
        (-2.7652, 0.1, None),  # 5
        (26.632, 0.7, 1.51633),
        (-3.1752, 0.1, None),
        (4.9616, 1.7, 1.51633),
        (-1.5434, 0.5, 1.84666),
        (-4.1618, d10, None),  # 10
        (INF, 0.0, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4976522A/embodiment-2")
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
print(json.dumps(out))
