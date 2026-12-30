"""Fisheye lens, 8 elements, 1 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (6.9312, 0.1281, 1.713),  # 1
    (0.7342, 0.57, None),
    (1.1931, 0.0961, 1.618),
    (0.7488, 0.3202, None),
    (1.7392, 0.4163, 1.60342),  # 5
    (-0.8257, 0.0961, 1.61762),
    (-17.467, 0.0961, None),
    (INF, 0.0897, 1.5186),
    (INF, 0.1921, None),
    (-2.3002, 0.1665, 1.48749),  # 10
    (-1.1058, 0.0064, None),
    (-43.146, 0.064, 1.80518),
    (1.6206, 0.1921, 1.5168),
    (-1.7648, 0.0064, None),
    (2.9724, 0.2562, 1.48749),  # 15
    (-3.3007, 2.418556, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4256373A/embodiment-2")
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
