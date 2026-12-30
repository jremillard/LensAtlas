"""Zoom lens, 13 elements, 38.799 to 146.853 mm, f/3.9 to 9.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d9, d14, d18, d23
    1: (2.2273, 9.7152, 3.7674, 7.6555, 14.7962),
    2: (7.61, 4.4285, 7.3613, 4.0613, 33.81978),
    3: (14.7855, 1.2558, 10.3543, 1.0687, 66.78046),
}


def rows(d3, d9, d14, d18, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (120.2315, 1.38, 1.86074),  # 1
        (43.7628, 4.4, 1.5186),
        (-53.8968, d3, None),
        (-40.1762, 1.26, 1.74809),
        (20.8189, 0.88, None),  # 5
        (21.3856, 2.76, 1.80458),
        (1851.4159, 1.6, None),
        (-21.7157, 1.26, 1.79668),
        (-52.5487, d9, None),
        (27.3726, 1.88, 1.62041),  # 10
        (-52.4243, 0.13, None),
        (30.8175, 2.51, 1.56384),
        (-30.7809, 1.26, 1.79631),
        (125.5814, d14, None),
        (INF, 1.88, None),  # 15
        (38.5145, 2.51, 1.51835),
        (-15.3596, 1.26, 1.80518),
        (-40.1933, d18, None),
        (109.9525, 2.89, 1.78472),
        (-24.7439, 1.26, 1.79668),  # 20
        (617.7218, 4.63, None),
        (-12.9093, 1.51, 1.79668),
        (-57.6176, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5666229A/embodiment-30")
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
