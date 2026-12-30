"""Zoom lens, 13 elements, 100 to 280 mm, f/4 to 4.5. Optiland 0.7.1.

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

POSITIONS = {  # d10, d26
    1: (140.8, 130.75),
    2: (46.42, 192.46),
    3: (0.92, 275.78),
}


def rows(d10, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (476.533, 18.37, 1.60311),  # 1
        (-31427.113, 0.46, None),
        (265.367, 6.74, 1.804),
        (74.316, 30.68, None),
        (1359.336, 14.41, 1.63636),  # 5
        (-204.127, 1.18, None),
        (-196.061, 4.43, 1.804),
        (292.534, 4.4, None),
        (120.943, 11.49, 1.80518),
        (239.607, d10, None),  # 10
        (154.329, 10.34, 1.713),
        (-2409.517, 0.24, None),
        (88.781, 10.51, 1.7725),
        (174.94, 9.73, None),
        (INF, 0.0, None),  # 15
        (89.161, 9.3, 1.713),
        (172.033, 2.99, None),
        (1281.339, 7.48, 1.84666),
        (59.078, 10.56, None),
        (231.158, 14.38, 1.762),  # 20
        (-165.225, 0.57, None),
        (-1151.822, 5.37, 1.56732),
        (-359.383, 4.04, 1.79952),
        (185.2, 10.35, None),
        (269.834, 7.01, 1.6668),  # 25
        (-564.432, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4586793A/example-3")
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
