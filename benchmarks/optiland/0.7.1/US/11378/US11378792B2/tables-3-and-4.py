"""Relay lens and phone camera lens of a smartphone microscope. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8  # not given in the patent
EPD = 0.53  # no value depends on it
DISTANCE = 5.89  # of the object

ROWS = [  # radius, thickness, index
    (22.298, 5.0, 1.51633),  # 1
    (-6.717, 2.0, 1.84666),
    (-11.402, 0.2, None),
    (9.785, 3.0, 1.51633),
    (INF, 3.0, None),  # 5
    (INF, 0.5, 1.52308),
    (INF, 0.0, None),
    (3.565, 1.2, 1.62041),
    (-17.768, 1.0, None),
    (-2.186, 0.6, 1.62004),  # 10
    (4.617, 0.8, None),
    (-65.01, 1.5, 1.62041),
    (-2.456, 6.6, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11378792B2/tables-3-and-4")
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
out["bf"] = focus(lens)
print(json.dumps(out))
