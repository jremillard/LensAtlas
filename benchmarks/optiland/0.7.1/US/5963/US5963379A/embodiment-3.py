"""Zoom lens, 7 elements, 28.5 to 58.8 mm, f/3.3 to 5.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d18
    1: (21.9458, 37.32219),
    2: (8.86408, 47.10895),
    3: (0.97352, 59.28804),
}


def rows(d9, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (INF, 2.6, None),  # 1
        (INF, 2.0, 1.5168),
        (INF, 1.0, None),
        (25.5, 1.5, 1.80384),
        (14.3512, 6.5, None),  # 5
        (-132.5599, 1.5, 1.796681),
        (39.6362, 1.0, None),
        (25.4667, 3.5, 1.804581),
        (98.0332, d9, None),
        (23.956, 2.5, 1.61272),  # 10
        (-129.8146, 1.0, None),
        (INF, 0.7, None),
        (15.9243, 4.276, 1.65844),
        (106.6488, 1.0, None),
        (-56.7662, 1.2, 1.7552),  # 15
        (13.713, 1.7, None),
        (-182.3408, 2.5, 1.60342),
        (-20.1835, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US5963379A/embodiment-3")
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
out["fg1"] = focal_length(build(table[3:9]))
out["fg2"] = focal_length(build(table[9:18]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
