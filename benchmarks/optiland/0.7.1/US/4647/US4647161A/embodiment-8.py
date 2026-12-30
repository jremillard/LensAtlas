"""Fisheye lens, 6 elements, 15.486 mm, f/1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.77  # no value depends on it

ROWS = [  # radius, thickness, index
    (39.0, 1.5, 1.78831),  # 1
    (17.3, 13.67, None),
    (105.0, 1.4, 1.62015),
    (14.5, 16.65, None),
    (INF, 1.0, 1.54),  # 5
    (INF, 1.0, None),
    (17.17, 1.0, 1.77314),
    (12.6, 3.0, 1.69761),
    (100.0, 11.41, None),
    (47.8, 3.7, 1.48656),  # 10
    (-8.58, 1.25, 1.7618),
    (-17.77, 36.971267, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4647161A/embodiment-8")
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
