"""Fisheye lens, 9 elements, 1 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (4.3046, 0.1299, 1.713),  # 1
    (0.8034, 0.5688, None),
    (1.5151, 0.0938, 1.618),
    (0.839, 0.3313, None),
    (7.0679, 0.125, 1.805),  # 5
    (INF, 0.0063, None),
    (2.0927, 0.4838, 1.5927),
    (-1.578, 0.1875, 1.6),
    (7.3459, 0.0806, None),
    (INF, 0.0938, 1.581),  # 10
    (INF, 0.25, None),
    (-4.7523, 0.05, 1.58144),
    (1.2959, 0.25, 1.65844),
    (-1.1273, 0.0063, None),
    (3.2103, 0.3125, 1.48749),  # 15
    (-0.8604, 0.0913, 1.80518),
    (-2.2499, 2.203647, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4412726A/embodiment-5")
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
