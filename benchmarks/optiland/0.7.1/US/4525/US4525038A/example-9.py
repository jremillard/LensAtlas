"""Fisheye lens, 6 elements, 15.8572 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.79  # no value depends on it

ROWS = [  # radius, thickness, index
    (42.2, 1.6, 1.62041),  # 1
    (17.7, 13.05, None),
    (87.0, 1.4, 1.713),
    (14.15, 18.56, None),
    (17.5, 1.75, 1.69981),  # 5
    (29.83, 0.7, None),
    (28.0, 2.07, 1.69981),
    (80.8, 4.85, None),
    (INF, 1.0, 1.54),
    (INF, 5.42, None),  # 10
    (51.0, 3.608, 1.4863),
    (-8.45, 1.3, 1.7618),
    (-17.5, 37.070713, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4525038A/example-9")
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
