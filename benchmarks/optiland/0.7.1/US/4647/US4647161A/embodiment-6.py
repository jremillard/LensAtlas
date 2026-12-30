"""Fisheye lens, 6 elements, 15.524 mm, f/1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.78  # no value depends on it

ROWS = [  # radius, thickness, index
    (39.69, 1.5, 1.744),  # 1
    (17.5, 13.44, None),
    (97.0, 1.4, 1.6583),
    (14.0, 16.6, None),
    (INF, 1.0, 1.54),  # 5
    (INF, 1.0, None),
    (16.75, 3.4, 1.68134),
    (90.0, 11.53, None),
    (49.3, 3.6, 1.48656),
    (-8.75, 0.65, 1.7847),  # 10
    (-24.2, 0.1, None),
    (-34.2, 1.2, 1.80741),
    (-22.5, 37.182219, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4647161A/embodiment-6")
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
