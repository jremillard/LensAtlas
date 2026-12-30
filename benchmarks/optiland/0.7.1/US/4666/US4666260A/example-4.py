"""Telephoto lens, 10 elements, 200 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d13, d17, d19
    1: (INF, 7.31, 49.94, 61.031148),
    2: (301.8, 60.91, 46.34, 61.248474),
}


def rows(d13, d17, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (100.422, 5.7, 1.48749),  # 1
        (1429.49, 0.5, None),
        (56.341, 9.02, 1.497),
        (854.349, 0.5, None),
        (51.589, 6.56, 1.497),  # 5
        (109.922, 3.07, None),
        (283.128, 7.0, 1.6134),
        (32.879, 10.0, None),
        (-117.511, 2.5, 1.63636),
        (136.356, 7.63, 1.6968),  # 10
        (-202.731, 0.2, None),
        (99.389, 3.57, 1.7725),
        (756.104, d13, None),
        (-230.002, 2.66, 1.80518),
        (-70.366, 0.1, None),  # 15
        (-81.76, 4.59, 1.7725),
        (51.723, d17, None),
        (78.773, 5.0, 1.51633),
        (-330.88, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4666260A/example-4")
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_2"] = focus(lens)
print(json.dumps(out))
