"""Projection lens, 9 elements, 59.197 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 859.8495  # of the object

ROWS = [  # radius, thickness, index
    (107.033, 3.0, 1.59143),  # 1
    (55.32, 11.0, None),
    (234.256, 8.5, 1.62408),
    (-215.585, 0.2, None),
    (114.654, 3.0, 1.66152),  # 5
    (42.615, 46.18, None),
    (-281.756, 2.0, 1.6966),
    (28.047, 7.5, 1.62408),
    (-681.778, 64.17, None),
    (-211.007, 2.0, 1.79192),  # 10
    (135.251, 7.6, 1.51825),
    (-105.699, 0.3, None),
    (-381.373, 6.7, 1.51825),
    (-88.427, 0.2, None),
    (238.375, 8.5, 1.51825),  # 15
    (-99.555, 170.7131, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5390048A/embodiment-1")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
print(json.dumps(out))
