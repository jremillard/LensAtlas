"""Zoom lens, 10 elements, 28.647 to 54.512 mm, f/3.5. Optiland 0.7.1.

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

POSITIONS = {  # d8, d20
    1: (36.742, 40.722825),
    2: (17.469, 49.439496),
    3: (3.389, 61.557481),
}


def rows(d8, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (72.6, 3.8, 1.76684),  # 1
        (30.519, 9.4, None),
        (3000.0, 5.2, 1.56732),
        (-60.5, 0.1, None),
        (-118.686, 4.3, 1.76684),  # 5
        (31.5, 6.4, None),
        (38.34, 3.5, 1.71736),
        (137.056, d8, None),
        (48.95, 5.5, 1.52),
        (2251.239, 0.1, None),  # 10
        (25.58, 5.2, 1.5168),
        (576.194, 0.1, None),
        (28.261, 5.0, 1.6172),
        (39.896, 3.7, None),
        (-71.6, 2.1, 1.74),  # 15
        (20.344, 2.5, None),
        (170.7, 3.7, 1.5725),
        (-32.0, 0.1, None),
        (97.717, 2.3, 1.62606),
        (-1452.182, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4189212A/example-7")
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
