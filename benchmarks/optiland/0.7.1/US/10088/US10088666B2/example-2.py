"""Endoscope zoom objective, 8 elements, 1 to 1.39 mm, f/10.2 to 13.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d14
    1: (1.244, 0.081),
    2: (0.027, 1.298),
}


def rows(d6, d14):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (INF, 0.358, 1.883),  # 1
        (1.341, 0.344, None),
        (-15.373, 0.433, 1.5927),
        (-3.355, 0.26, None),
        (-1.113, 0.727, 1.7725),  # 5
        (-1.374, d6, None),
        (INF, 0.109, None),
        (1.315, 0.856, 1.883),
        (1.231, 0.212, None),
        (5.476, 0.269, 1.84666),  # 10
        (1.03, 0.599, 1.7725),
        (-1.845, 0.053, None),
        (-3.99, 0.269, 1.76182),
        (-8.437, d14, None),
        (3.615, 0.388, 1.51742),  # 15
        (INF, 0.622, None),
        (INF, 0.896, 1.51407),
        (INF, 0.269, 1.51),
        (INF, 0.049, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10088666B2/example-2")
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
print(json.dumps(out))
