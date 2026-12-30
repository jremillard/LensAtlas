"""Relay lens from a spherical image to a flat sensor, 0.87x. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.27  # no value depends on it
DISTANCE = 1.15  # of the object

ROWS = [  # radius, thickness, index
    (4.426, 15.0, 1.883),  # 1
    (-7.763, 0.75, None),
    (-3.999, 4.5, 1.5231),
    (12.498, 1.939, 1.816),
    (-17.146, 2.0, None),  # 5
    (INF, 2.0, None),
    (5.702, 1.939, 1.6324),
    (-3.508, 4.5, 1.6727),
    (3.999, 0.75, None),
    (12.907, 5.589, 2.0222),  # 10
    (-12.72, 1.0, None),
    (9.999, 1.5, 2.1029),
    (14.723, 4.0, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10185134B2/table-7")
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


out = {}
lens = build(ROWS, distance=DISTANCE)
out["image"] = focus(lens)
print(json.dumps(out))
