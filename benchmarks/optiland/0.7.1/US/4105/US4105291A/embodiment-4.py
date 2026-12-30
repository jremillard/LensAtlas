"""Zoom lens, 13 elements, 8.71539 to 20.69907 mm, f/0.98. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.44  # no value depends on it

POSITIONS = {  # d5, d10, d12, d24
    1: (1.442, 12.079, 8.8, 7.365904),
    2: (7.919, 7.876, 6.525, 7.36658),
    3: (12.122, 1.398, 8.8, 7.368338),
}


def rows(d5, d10, d12, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (97.596, 1.75, 1.8051),  # 1
        (36.499, 7.23, 1.5891),
        (-89.454, 0.15, None),
        (25.412, 4.79, 1.5891),
        (100.536, d5, None),  # 5
        (-165.989, 0.9, 1.5891),
        (11.234, 3.36, None),
        (-19.499, 0.9, 1.5163),
        (13.673, 2.6, 1.8051),
        (48.356, d10, None),  # 10
        (32.86, 2.81, 1.5891),
        (-59.851, d12, None),
        (INF, 2.5, None),
        (31.921, 2.2, 1.7725),
        (-456.437, 0.1, None),  # 15
        (22.437, 2.52, 1.7725),
        (-97.462, 0.84, None),
        (-17.034, 4.61, 1.8051),
        (13.541, 3.7, None),
        (45.087, 5.81, 1.7725),  # 20
        (-14.299, 0.1, None),
        (13.193, 4.59, 1.7725),
        (-24.712, 0.6, 1.8051),
        (38.649, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4105291A/embodiment-4")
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["f_a"] = focal_length(build(table[0:5]))
out["f_b"] = focal_length(build(table[5:10]))
out["f_c"] = focal_length(build(table[10:12]))
out["f_d"] = focal_length(build(table[13:24]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
