"""Fisheye lens, 5 elements, 16.8633 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.84  # no value depends on it

ROWS = [  # radius, thickness, index
    (56.0, 1.2, 1.62015),  # 1
    (20.0, 12.5, None),
    (-370.0, 1.8, 1.4863),
    (13.8, 17.85, None),
    (16.4, 3.0, 1.70181),  # 5
    (65.7, 4.0, None),
    (INF, 1.0, 1.518),
    (INF, 6.45, None),
    (57.5, 3.7, 1.53315),
    (-8.25, 2.65, 1.80518),  # 10
    (-18.4, 37.041419, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4525038A/example-5")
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
