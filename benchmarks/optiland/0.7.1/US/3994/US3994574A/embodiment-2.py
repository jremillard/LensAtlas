"""Camera lens, 8 elements, 1 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (2.0484, 0.1225, 1.6968),  # 1
    (6.1367, 0.0041, None),
    (0.9831, 0.0408, 1.6129),
    (0.3756, 0.1487, None),
    (2.1516, 0.0408, 1.6385),  # 5
    (0.59, 0.0968, None),
    (0.8522, 0.5513, 1.8052),
    (16.8323, 0.0796, None),
    (5.0069, 0.1776, 1.7292),
    (-0.9993, 0.0694, 1.8052),  # 10
    (2.1113, 0.0408, None),
    (-2.3655, 0.0817, 1.6968),
    (-0.7024, 0.0041, None),
    (-4.704, 0.0784, 1.6968),
    (-1.0036, 1.531191, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US3994574A/embodiment-2")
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
