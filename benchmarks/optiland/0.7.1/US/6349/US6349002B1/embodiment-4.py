"""Zoom lens, 7 elements, 7.2 to 13.7 mm, f/3.75 to 5.19. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.36  # no value depends on it

POSITIONS = {  # d3, d12, d16
    1: (18.26391, 1.27726, 4.064684),
    2: (12.23308, 5.09356, 4.064788),
    3: (8.04485, 10.13655, 4.064934),
}


def rows(d3, d12, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (35.9002, 2.2, 1.84666),  # 1
        (205.6622, 1.0, 1.713),
        (9.3717, d3, None),
        (INF, 0.8, None),
        (26.6714, 1.4, 1.62374),  # 5
        (-11.3111, 0.1, None),
        (5.2072, 1.4, 1.65844),
        (12.944, 1.2, None),
        (-24.391, 1.0, 1.84666),
        (5.4385, 0.8, None),  # 10
        (-8.564, 1.8, 1.744),
        (-6.2853, d12, None),
        (15.0853, 2.8, 1.58913),
        (-27.7208, 0.5, None),
        (INF, 3.34, 1.5168),  # 15
        (INF, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6349002B1/embodiment-4")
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
