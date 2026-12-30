"""Zoom lens, 14 elements, 10.5 to 105 mm, f/1.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12  # not given in the patent
EPD = 0.53  # no value depends on it

POSITIONS = {  # d5, d10, d12, d24
    1: (0.96, 50.07, 5.12, 13.45),
    2: (30.8, 15.74, 9.61, 13.45),
    3: (46.55, 4.48, 5.12, 13.45),
}


def rows(d5, d10, d12, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (97.177, 1.3, 1.80518),  # 1
        (53.212, 12.5, 1.6516),
        (-799.589, 0.1, None),
        (55.667, 7.0, 1.5186),
        (172.998, d5, None),  # 5
        (167.781, 1.0, 1.6516),
        (16.132, 6.1, None),
        (-23.692, 1.0, 1.58913),
        (18.905, 4.0, 1.72825),
        (330.951, d10, None),  # 10
        (-24.955, 1.0, 1.60311),
        (-349.908, d12, None),
        (-211.0, 3.4, 1.74443),
        (-30.53, 0.1, None),
        (66.041, 6.8, 1.58913),  # 15
        (-24.732, 1.1, 1.7847),
        (-83.595, 0.1, None),
        (40.841, 2.6, 1.713),
        (167.23, 30.0, None),
        (48.248, 1.0, 1.7495),  # 20
        (10.845, 5.0, 1.56883),
        (-115.462, 1.0, None),
        (60.0, 2.1, 1.79631),
        (-336.344, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4437733A/embodiment-4")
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
