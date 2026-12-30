"""Projection lens, 9 elements, 59.412 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 859.7557  # of the object

ROWS = [  # radius, thickness, index
    (140.687, 3.0, 1.59143),  # 1
    (60.665, 11.0, None),
    (154.254, 13.0, 1.62408),
    (-226.9, 0.2, None),
    (125.469, 3.0, 1.66152),  # 5
    (41.048, 42.37, None),
    (363.713, 7.5, 1.62408),
    (-43.43, 2.0, 1.6966),
    (209.503, 74.79, None),
    (-216.06, 2.0, 1.79192),  # 10
    (167.098, 8.5, 1.51825),
    (-93.405, 0.3, None),
    (-795.107, 6.7, 1.51825),
    (-113.778, 0.2, None),
    (186.504, 8.5, 1.51825),  # 15
    (-135.537, 170.7167, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5390048A/embodiment-3")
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
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
print(json.dumps(out))
