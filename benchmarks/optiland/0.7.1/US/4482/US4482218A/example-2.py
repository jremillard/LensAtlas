"""Zoom lens, 14 elements, 14.001 to 66.506 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17
EPD = 0.7  # no value depends on it

POSITIONS = {  # d5, d10, d14, d28
    1: (1.187, 22.277, 7.295, 13.019),
    2: (14.8922, 16.224, -0.3572, 13.019),
    3: (21.8441, 1.6398, 7.2751, 13.019),
}


def rows(d5, d10, d14, d28):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (95.272, 1.4, 1.80518),  # 1
        (39.047, 7.32, 1.58913),
        (-114.42, 0.15, None),
        (30.544, 4.58, 1.58913),
        (106.731, d5, None),  # 5
        (149.915, 0.9, 1.58913),
        (12.095, 2.86, None),
        (-17.698, 0.9, 1.6935),
        (14.436, 2.87, 1.80518),
        (288.052, d10, None),  # 10
        (52.498, 1.0, 1.64769),
        (18.896, 0.47, None),
        (20.251, 3.61, 1.53996),
        (-32.43, d14, None),
        (INF, 7.5, 1.51633),  # 15
        (INF, 2.0, None),
        (INF, 1.68, None),
        (21.818, 3.45, 1.62041),
        (116.33, 7.37, None),
        (INF, 4.25, None),  # 20
        (-86.174, 4.2, 1.80518),
        (15.402, 3.88, None),
        (30.872, 4.03, 1.60311),
        (-34.423, 0.5, None),
        (26.715, 4.88, 1.57135),  # 25
        (-46.357, 2.0, None),
        (INF, 6.0, 1.51633),
        (INF, d28, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4482218A/example-2")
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
