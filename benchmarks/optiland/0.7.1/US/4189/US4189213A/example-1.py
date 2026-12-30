"""Zoom lens, 13 elements, 50 to 297.267 mm, f/4.5. Optiland 0.7.1.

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

POSITIONS = {  # d5, d10, d15, d23
    1: (1.107, 104.031, 4.512, 40.070488),
    2: (41.977, 48.89, 18.783, 40.069602),
    3: (67.285, 2.247, 40.116, 40.073511),
}


def rows(d5, d10, d15, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (308.3, 2.0, 1.7495),  # 1
        (111.0, 12.0, 1.50032),
        (-388.141, 0.2, None),
        (106.7, 8.0, 1.52),
        (2072.54, d5, None),  # 5
        (2900.0, 2.0, 1.713),
        (46.959, 9.2, None),
        (-65.2, 2.0, 1.62041),
        (39.92, 7.1, 1.68893),
        (-511.394, d10, None),  # 10
        (415.9, 5.1, 1.52),
        (-83.802, 0.2, None),
        (68.5, 10.2, 1.52),
        (-48.65, 2.0, 1.80518),
        (-97.436, d15, None),  # 15
        (-123.5, 2.0, 1.713),
        (92.434, 1.502, None),
        (35.47, 5.4, 1.56138),
        (88.858, 58.5, None),
        (-21.321, 2.4, 1.76684),  # 20
        (-34.769, 0.2, None),
        (78.649, 5.4, 1.51823),
        (-131.454, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4189213A/example-1")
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
