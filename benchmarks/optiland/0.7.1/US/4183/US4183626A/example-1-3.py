"""Telephoto lens, 9 elements, 1000 mm, f/8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (576.371, 14.064, 1.55671),  # 1
    (INF, 0.938, None),
    (359.618, 22.972, 1.60311),
    (-715.098, 11.017, 1.52944),
    (377.482, 0.938, None),  # 5
    (271.054, 23.441, 1.60311),
    (-957.2, 10.314, 1.52944),
    (345.959, 92.046, None),
    (-2119.242, 12.189, 1.60729),
    (-202.105, 8.907, 1.65412),  # 10
    (244.869, 156.649, None),
    (-3164.588, 11.134, 1.56384),
    (630.793, 22.902, 1.70181),
    (-557.93, 580.918, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4183626A/example-1-3")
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
out["bf"] = focus(lens)
print(json.dumps(out))
