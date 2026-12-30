"""Zoom lens, 8 elements, 28.9 to 77.6 mm, f/3.7 to 4.9. Optiland 0.7.1.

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

POSITIONS = {  # d8, d16
    1: (47.4, 43.976535),
    2: (16.74, 63.114437),
    3: (4.08, 84.33191),
}


def rows(d8, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (1000.0, 2.88, 1.72),  # 1
        (-297.746, 0.1, None),
        (106.695, 1.93, 1.834),
        (23.311, 7.08, None),
        (339.964, 1.6, 1.7725),  # 5
        (42.302, 2.93, None),
        (36.155, 4.7, 1.80518),
        (174.306, d8, None),
        (47.094, 4.3, 1.67003),
        (-96.861, 0.1, None),  # 10
        (20.394, 5.57, 1.51454),
        (352.297, 0.7, None),
        (-145.314, 8.59, 1.80518),
        (18.53, 3.3, None),
        (151.526, 3.2, 1.56732),  # 15
        (-35.485, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5331464A/example-1")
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
