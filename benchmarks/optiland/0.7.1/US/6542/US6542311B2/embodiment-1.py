"""Zoom projection lens, 1.1 times. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d4, d8, d12, d14
    1: (0.441, 0.335, 0.29, 0.302),
    2: (0.394, 0.309, 0.38, 0.286),
    3: (0.351, 0.285, 0.472, 0.261),
}


def rows(d4, d8, d12, d14):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (1.416, 0.051, 1.804),  # 1
        (0.795, 0.313, None),
        (-3.798, 0.051, 1.51633),
        (1.782, d4, None),
        (3.647, 0.249, 1.713),  # 5
        (-2.315, 0.008, None),
        (1.513, 0.161, 1.78472),
        (6.706, d8, None),
        (-11.765, 0.038, 1.84666),
        (1.611, 0.003, None),  # 10
        (1.745, 0.154, 1.63854),
        (-1.641, d12, None),
        (1.404, 0.038, 1.62299),
        (0.826, d14, None),
        (-0.534, 0.042, 1.80518),  # 15
        (4.242, 0.309, 1.51633),
        (-0.76, 0.008, None),
        (-32.755, 0.265, 1.7725),
        (-1.258, 0.008, None),
        (2.815, 0.218, 1.834),  # 20
        (-6.295, 0.3, None),
        (INF, 1.167, 1.51633),
        (INF, 0.08063645, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6542311B2/embodiment-1")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
