"""Zoom lens, 14 elements, 11 to 88 mm, f/1.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12  # not given in the patent
EPD = 0.56  # no value depends on it

POSITIONS = {  # d5, d10, d12, d24
    1: (0.89, 41.97, 2.11, 11.43),
    2: (25.76, 13.27, 5.93, 11.43),
    3: (39.85, 3.26, 1.86, 11.43),
}


def rows(d5, d10, d12, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (87.62, 1.3, 1.80518),  # 1
        (47.0, 10.3, 1.6516),
        (-401.7, 0.1, None),
        (49.64, 5.4, 1.5168),
        (129.551, d5, None),  # 5
        (89.89, 1.0, 1.713),
        (15.41, 5.8, None),
        (-20.4, 1.0, 1.58913),
        (18.05, 3.9, 1.71736),
        (-298.366, d10, None),  # 10
        (-23.88, 1.0, 1.60311),
        (-227.227, d12, None),
        (-158.642, 3.2, 1.713),
        (-29.277, 0.1, None),
        (61.016, 5.9, 1.58913),  # 15
        (-22.4, 1.0, 1.80518),
        (-50.736, 0.3, None),
        (INF, 10.0, 1.57501),
        (INF, 4.0, None),
        (40.658, 2.5, 1.74443),  # 20
        (103.601, 29.7, None),
        (16.288, 1.0, 1.7552),
        (8.967, 6.0, 1.56883),
        (-1564.799, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4437733A/embodiment-3")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
out["fg1"] = focal_length(build(table[0:5]))
out["fg2"] = focal_length(build(table[5:10]))
out["fg3"] = focal_length(build(table[10:12]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
