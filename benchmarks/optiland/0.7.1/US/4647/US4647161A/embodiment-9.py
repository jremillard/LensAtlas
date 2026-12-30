"""Fisheye lens, 6 elements, 14.414 mm, f/1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.72  # no value depends on it

ROWS = [  # radius, thickness, index
    (54.45, 1.6, 1.6968),  # 1
    (18.26, 13.86, None),
    (74.25, 1.4, 1.69673),
    (14.01, 17.12, None),
    (INF, 1.0, 1.54),  # 5
    (INF, 1.0, None),
    (16.5, 0.9, 1.6779),
    (11.9, 2.5, 1.68064),
    (78.0, 10.87, None),
    (48.51, 3.58, 1.48656),  # 10
    (-8.3, 1.75, 1.80518),
    (-16.3844, 36.897669, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4647161A/embodiment-9")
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
