"""Macro lens, 9 elements, 100 mm, f/2.8. Optiland 0.7.1.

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

POSITIONS = {  # object distance, d11, d17
    1: (INF, 2.03, 37.544892),
    2: (147.520627, 66.12, 37.527746),
}


def rows(d11, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (86.526, 4.07, 1.7859),  # 1
        (-4267.522, 0.1, None),
        (36.83, 7.65, 1.788),
        (66.795, 2.33, None),
        (141.154, 4.06, 1.76182),  # 5
        (30.113, 16.01, None),
        (-30.32, 2.24, 1.7618),
        (-70.372, 8.64, 1.81554),
        (-40.206, 0.1, None),
        (171.267, 5.09, 1.7725),  # 10
        (-92.122, d11, None),
        (-115.406, 6.13, 1.80518),
        (-64.414, 14.08, None),
        (-43.997, 2.45, 1.85026),
        (114.325, 1.55, None),  # 15
        (85.374, 7.63, 1.64769),
        (-103.353, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4653876A/example-2")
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
print(json.dumps(out))
