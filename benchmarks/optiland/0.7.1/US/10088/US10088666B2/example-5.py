"""Endoscope zoom objective, 7 elements, 0.99 to 1.32 mm, f/5.7 to 7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.049  # no value depends on it

POSITIONS = {  # d4, d12
    1: (1.274, 0.396),
    2: (0.167, 1.502),
}


def rows(d4, d12):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (INF, 0.335, 1.883),  # 1
        (1.819, 0.637, None),
        (-1.257, 0.838, 1.883),
        (-1.589, d4, None),
        (INF, 0.067, None),  # 5
        (1.427, 0.67, 1.883),
        (1.387, 0.251, None),
        (-3.59, 0.335, 1.804),
        (-1.41, 0.243, None),
        (-12.863, 0.251, 1.95906),  # 10
        (3.069, 0.503, 1.7725),
        (-3.069, d12, None),
        (2.546, 0.335, 1.72916),
        (3.875, 0.574, None),
        (INF, 0.75, 1.51407),  # 15
        (INF, 0.27, 1.51),
        (INF, 0.052, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10088666B2/example-5")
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
