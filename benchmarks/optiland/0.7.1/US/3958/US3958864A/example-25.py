"""Camera lens, 10 elements, 1 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (1.98, 0.065, 1.621),  # 1
    (0.79, 0.31, None),
    (-6.8, 0.285, 1.688),
    (-3.4, 0.005, None),
    (1.0, 0.065, 1.785),  # 5
    (0.581, 0.27, None),
    (1.0, 0.155, 1.744),
    (-5.5, 0.1053, None),
    (-3.4, 0.125, 1.744),
    (-1.63, 0.116, 1.64),  # 10
    (-1.146, 0.08, None),
    (1.146, 0.078, 1.691),
    (1.32, 0.126, None),
    (-0.7556, 0.042, 1.847),
    (2.1873, 0.065, None),  # 15
    (-1.7545, 0.1225, 1.713),
    (-0.6594, 0.0025, None),
    (7.0504, 0.1525, 1.744),
    (-1.398065, 1.2598, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US3958864A/example-25")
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
