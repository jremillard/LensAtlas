"""Camera lens, 11 elements, 1 mm, f/1.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (3.25586, 0.139391, 1.62299),  # 1
    (1.69156, 0.412113, None),
    (5.78979, 0.343428, 1.6425),
    (-5.87383, 0.460597, None),
    (1.99604, 0.056565, 1.744),  # 5
    (0.80039, 0.569686, None),
    (-1.25941, 0.428275, 1.62004),
    (-1.9255, 0.149492, None),
    (3.78696, 0.175754, 1.6425),
    (117.1978, 0.218178, None),  # 10
    (1.70381, 0.298984, 1.7847),
    (-9.44427, 0.391104, None),
    (-4.56597, 0.076766, 1.80518),
    (1.47541, 0.183835, None),
    (-8.41722, 0.064645, 1.7847),  # 15
    (1.16357, 0.410093, 1.713),
    (-2.47696, 0.00404, None),
    (3.84187, 0.191916, 1.6425),
    (-3.95403, 0.00404, None),
    (1.96752, 0.212117, 1.56384),  # 20
    (-7.94652, 1.59591, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4025169A/example-5")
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
