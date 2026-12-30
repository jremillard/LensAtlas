"""Zoom projection lens, 1.4 times. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 0.05  # no value depends on it

POSITIONS = {  # d8, d12, d16, d20
    1: (0.388, 0.009, 0.169, 0.312),
    2: (0.213, 0.031, 0.375, 0.257),
    3: (0.077, 0.064, 0.58, 0.156),
}


def rows(d8, d12, d16, d20):
    """Surfaces 1 to 31: radius, thickness, index."""
    return [
        (1.777, 0.115, 1.834),  # 1
        (-184.771, 0.259, None),
        (21.826, 0.041, 1.497),
        (0.777, 0.105, None),
        (-1.6, 0.038, 1.7552),  # 5
        (1.14, 0.109, None),
        (1.644, 0.058, 1.84666),
        (10.341, d8, None),
        (2.337, 0.069, 1.72916),
        (-2.63, 0.171, None),  # 10
        (0.9, 0.067, 1.7725),
        (4.016, d12, None),
        (0.851, 0.112, 1.6968),
        (-2.875, 0.015, None),
        (-2.289, 0.032, 1.69895),  # 15
        (0.52, d16, None),
        (-1.347, 0.029, 1.48749),
        (0.756, 0.015, None),
        (0.792, 0.062, 1.801),
        (2.527, d20, None),  # 20
        (-1.391, 0.035, 1.76182),
        (1.85, 0.028, None),
        (74.75, 0.078, 1.7725),
        (-1.128, 0.004, None),
        (1.378, 0.089, 1.804),  # 25
        (-4.814, 0.223, None),
        (1.199, 0.098, 1.62041),
        (INF, 0.117, None),
        (INF, 0.549, 1.51633),
        (INF, 0.024, None),  # 30
        (INF, 0.05305121, None),  # 31
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6989940B2/embodiment-4")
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
