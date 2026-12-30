"""Endoscope objective, 7 elements, 1 to 0.987 mm, f/9 to 11.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.049  # no value depends on it

POSITIONS = {  # object distance, d10, d13
    1: (9.909, 0.635, 0.397),
    2: (3.963, 0.507, 0.525),
}


def rows(d10, d13):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (3.727, 0.347, 1.883),  # 1
        (1.531, 0.702, None),
        (6.02, 0.347, 1.90366),
        (1.511, 0.451, None),
        (-27.8141, 0.472, 1.83481),  # 5
        (2.6494, 1.382, 1.69895),
        (-2.227, 1.317, None),
        (INF, 0.27, None),
        (-2.433, 0.75, 1.497),
        (-1.236, d10, None),  # 10
        (24.4857, 0.91, 1.53775),
        (-1.265, 0.396, 1.89286),
        (-2.1036, d13, None),
        (INF, 3.171, 1.5592),
        (INF, 0.297, 1.51633),  # 15
        (INF, 0.05, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12153204B2/example-3")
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
lens = build(table, distance=distance)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["bf_2"] = focus(lens)
print(json.dumps(out))
