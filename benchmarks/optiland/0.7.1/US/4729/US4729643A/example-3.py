"""Zoom lens, 13 elements, 71.97 to 202.54 mm, f/4.12 to 5.78. Optiland 0.7.1.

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

POSITIONS = {  # d3, d10, d22
    1: (3.267, 22.259, 43.457),
    2: (24.111, 12.756, 46.289),
    3: (31.609, 1.399, 64.317),
}


def rows(d3, d10, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (47.017, 1.4, 1.80518),  # 1
        (34.546, 7.0, 1.5168),
        (-439.705, d3, None),
        (-95.125, 1.0, 1.6935),
        (58.63, 1.6, None),  # 5
        (-161.645, 1.0, 1.6935),
        (32.668, 3.6, 1.78472),
        (-240.205, 1.1, None),
        (-51.674, 1.0, 1.6935),
        (505.18, d10, None),  # 10
        (1289.983, 2.9, 1.48749),
        (-47.947, 0.11, None),
        (41.295, 5.7, 1.5168),
        (-39.96, 1.0, 1.80518),
        (345.901, 0.25, None),  # 15
        (34.254, 3.56, 1.5168),
        (704.282, 17.9, None),
        (64.837, 1.0, 1.744),
        (19.19, 4.25, 1.5927),
        (-64.982, 9.0, None),  # 20
        (-21.305, 1.0, 1.6968),
        (-228.613, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4729643A/example-3")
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
