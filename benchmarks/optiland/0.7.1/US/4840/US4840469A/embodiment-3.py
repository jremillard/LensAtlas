"""Zoom lens, 12 elements, 71.5 to 205.006 mm, f/4.1 to 5.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 18  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d21
    1: (1.741, 16.985, 40.922),
    2: (28.503, 7.923, 51.636),
    3: (36.546, 1.065, 68.755),
}


def rows(d5, d10, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (124.745, 3.7, 1.5168),  # 1
        (4325.365, 0.1, None),
        (87.61, 2.0, 1.80458),
        (52.453, 7.7, 1.5168),
        (-416.542, d5, None),  # 5
        (-150.751, 1.2, 1.6516),
        (20.543, 3.4, 1.86074),
        (36.37, 4.2, None),
        (-35.484, 1.2, 1.6516),
        (2543.972, d10, None),  # 10
        (103.308, 4.5, 1.50137),
        (-38.149, 0.2, None),
        (64.331, 5.3, 1.5186),
        (-31.533, 1.4, 1.7552),
        (-368.87, 0.8, None),  # 15
        (29.048, 3.6, 1.6935),
        (44.423, 40.2, None),
        (-18.138, 2.1, 1.76684),
        (-28.876, 0.2, None),
        (-4032.012, 2.8, 1.72825),  # 20
        (-71.662, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4840469A/embodiment-3")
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
