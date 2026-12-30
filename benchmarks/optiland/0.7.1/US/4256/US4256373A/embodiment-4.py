"""Fisheye lens, 9 elements, 1 mm, f/2.8. Optiland 0.7.1.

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
    (4.4152, 0.1308, 1.713),  # 1
    (0.7993, 0.5754, None),
    (2.3789, 0.0981, 1.618),
    (0.7901, 0.3269, None),
    (1.2916, 0.425, 1.59551),  # 5
    (-0.746, 0.0981, 1.618),
    (-7.6734, 0.1961, None),
    (INF, 0.0915, 1.5186),
    (INF, 0.1961, None),
    (-3.5297, 0.0654, 1.71736),  # 10
    (1.1708, 0.1308, 1.62041),
    (-1.7175, 0.0065, None),
    (-23.998, 0.1635, 1.62041),
    (-1.7042, 0.0065, None),
    (28.172, 0.2615, 1.48749),  # 15
    (-0.9918, 0.0654, 1.80518),
    (-1.6757, 2.376285, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4256373A/embodiment-4")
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
