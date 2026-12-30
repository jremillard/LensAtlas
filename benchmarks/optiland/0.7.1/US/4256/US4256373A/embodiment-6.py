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
    (5.3911, 0.1236, 1.713),  # 1
    (0.7271, 0.5437, None),
    (1.2077, 0.0927, 1.618),
    (0.773, 0.3089, None),
    (1.2695, 0.4016, 1.59551),  # 5
    (-0.7588, 0.0927, 1.618),
    (-6.3137, 0.0309, None),
    (INF, 0.0865, 1.5186),
    (INF, 0.1544, None),
    (-1.8331, 0.0618, 1.80518),  # 10
    (1.4365, 0.1853, 1.5168),
    (-1.3977, 0.0062, None),
    (-14.806, 0.1359, 1.62041),
    (-1.5592, 0.0062, None),
    (17.99, 0.1853, 1.62041),  # 15
    (-1.756, 2.313572, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4256373A/embodiment-6")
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
