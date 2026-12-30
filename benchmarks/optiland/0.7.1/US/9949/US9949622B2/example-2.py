"""Endoscope objective, 9 elements, 0.71 mm, f/3.54 to 3.49. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.035  # no value depends on it

POSITIONS = {  # d7, d9
    1: (0.21, 1.32),
    2: (0.75, 0.78),
}


def rows(d7, d9):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (INF, 0.41, 1.883),  # 1
        (1.148, 0.52, None),
        (INF, 0.62, 1.521),
        (INF, 0.21, None),
        (-5.04, 0.21, 1.883),  # 5
        (1.37, 0.78, 1.84666),
        (-10.799, d7, None),
        (1.394, 0.41, 1.48749),
        (1.623, d9, None),
        (-4.845, 0.83, 1.64769),  # 10
        (-0.94, 0.21, 1.883),
        (-2.618, 0.06, None),
        (INF, 0.0, None),
        (INF, 0.87, 1.48749),
        (-2.246, 0.06, None),  # 15
        (5.696, 0.67, 1.48749),
        (-1.477, 0.31, 1.92286),
        (-2.201, 3.62, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9949622B2/example-2")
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
