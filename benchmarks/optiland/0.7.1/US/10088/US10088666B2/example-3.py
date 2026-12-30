"""Endoscope zoom objective, 8 elements, 0.96 to 1.32 mm, f/6.9 to 8.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.048  # no value depends on it

POSITIONS = {  # d6, d14
    1: (1.235, 0.085),
    2: (0.094, 1.227),
}


def rows(d6, d14):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (INF, 0.341, 1.883),  # 1
        (1.297, 0.37, None),
        (-11.97, 0.386, 1.5927),
        (-3.153, 0.291, None),
        (-1.003, 0.619, 1.7725),  # 5
        (-1.238, d6, None),
        (INF, 0.105, None),
        (1.254, 0.817, 1.883),
        (1.227, 0.199, None),
        (5.125, 0.256, 1.84666),  # 10
        (0.922, 0.543, 1.7725),
        (-2.153, 0.065, None),
        (-6.885, 0.256, 1.84666),
        (-10.262, d14, None),
        (3.747, 0.353, 1.51742),  # 15
        (INF, 0.589, None),
        (INF, 0.852, 1.51407),
        (INF, 0.256, 1.51),
        (INF, 0.051, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10088666B2/example-3")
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
