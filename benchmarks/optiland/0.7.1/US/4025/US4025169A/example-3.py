"""Camera lens, 12 elements, 1 mm, f/1.33. Optiland 0.7.1.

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
    (3.78696, 0.16425, 1.6425),
    (INF, 0.01, None),  # 10
    (4.050827, 0.17847, 1.7847),
    (INF, 0.02, None),
    (4.183696, 0.624055, 1.786),
    (-4.183696, 0.2679, None),
    (-4.050827, 0.08, 1.80518),  # 15
    (1.50027, 0.249073, None),
    (-8.4172, 0.0646458, 1.7847),
    (1.16357, 0.410093, 1.713),
    (-2.47696, 0.00404, None),
    (3.84187, 0.191916, 1.6425),  # 20
    (-3.95403, 0.00404, None),
    (1.96752, 0.212117, 1.56384),
    (-7.94652, 1.5959, None),  # 23
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4025169A/example-3")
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
