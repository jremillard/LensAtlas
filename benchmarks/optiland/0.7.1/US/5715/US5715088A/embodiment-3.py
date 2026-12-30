"""Zoom lens, 12 elements, 71.484 to 204.986 mm, f/4.08 to 5.48. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d21
    1: (1.741, 16.955, 40.894517),
    2: (36.548, 1.035, 68.721377),
}


def rows(d5, d10, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (124.745, 3.7, 1.5168),  # 1
        (4325.365, 0.1, None),
        (87.61, 2.0, 1.80458),
        (52.453, 7.7, 1.5168),
        (-416.541, d5, None),  # 5
        (-150.751, 1.2, 1.6516),
        (20.543, 3.4, 1.86074),
        (36.374, 4.2, None),
        (-35.484, 1.2, 1.6516),
        (2544.21, d10, None),  # 10
        (102.637, 4.5, 1.50137),
        (-38.242, 0.2, None),
        (64.391, 5.3, 1.5186),
        (-31.604, 1.4, 1.7552),
        (-370.566, 0.8, None),  # 15
        (29.236, 3.6, 1.713),
        (44.126, 40.2, None),
        (-18.138, 2.1, 1.76684),
        (-28.876, 0.2, None),
        (-4032.011, 2.8, 1.72825),  # 20
        (-71.443, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5715088A/embodiment-3")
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
