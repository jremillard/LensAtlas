"""Zoom lens, 10 elements, 38.803 to 110.513 mm, f/4.1 to 8.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d7, d9, d13, d19
    1: (2.1349, 4.0186, 2.2605, 15.0698, 9.738539),
    2: (15.9488, 1.507, 4.7721, 1.2558, 53.06914),
}


def rows(d3, d7, d9, d13, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (45.6311, 3.642, 1.5186),  # 1
        (-40.2867, 1.381, 1.86074),
        (-70.8697, d3, None),
        (-20.1996, 1.256, 1.7481),
        (22.4492, 1.005, None),  # 5
        (19.781, 1.758, 1.86074),
        (54.9186, d7, None),
        (124.3705, 1.884, 1.5186),
        (-25.1309, d9, None),
        (INF, 1.884, None),  # 10
        (37.8178, 3.265, 1.53996),
        (-10.9017, 1.256, 1.80518),
        (-21.5565, d13, None),
        (-164.4925, 2.888, 1.80518),
        (-27.463, 1.223, None),  # 15
        (-44.5542, 1.381, 1.84042),
        (-1507.8848, 3.998, None),
        (-15.8427, 1.507, 1.77279),
        (-207.8983, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5666229A/embodiment-12")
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
print(json.dumps(out))
