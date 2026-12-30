"""Lithography lens for 5:1 reduction, NA 0.35, all fused silica, example 1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.4047  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 648.3731  # of the object

ROWS = [  # radius, thickness, index
    (378.90958, 15.24, 1.469617),  # 1
    (-533.82418, 0.0, None),
    (156.33954, 15.24, 1.469617),
    (930.81094, 0.0, None),
    (83.71586, 45.3136, 1.469617),  # 5
    (46.71822, 17.78, None),
    (-131.52628, 7.62, 1.469617),
    (262.19658, 36.03244, None),
    (-54.98338, 6.14934, 1.469617),
    (-76.78928, 2.54, None),  # 10
    (644.81202, 31.75, 1.469617),
    (-117.7671, 0.0, None),
    (470.2429, 50.8, 1.469617),
    (-305.99634, 2.54, None),
    (122.77344, 31.75, 1.469617),  # 15
    (-357.77932, 1.27, None),
    (101.092, 16.51, 1.469617),
    (285.12516, 23.46706, None),
    (46.97476, 6.35, 1.469617),
    (36.0426, 22.987, None),  # 20
    (-56.25592, 3.81, 1.469617),
    (-116.9543, 15.24, None),  # 22
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4770477A/example-1")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
# The patent leaves out the minus sign.
out["magnification"] = abs(magnification(lens))
out["image"] = focus(lens)
print(json.dumps(out))
