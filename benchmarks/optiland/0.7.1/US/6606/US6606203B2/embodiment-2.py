"""Zoom eyepiece for binoculars or telescopes, 6 elements, 10 to 20 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.5  # no value depends on it

POSITIONS = {  # d3, d7, d10
    1: (3.52, 31.85, -15.72),
    2: (12.43, 18.18, -10.96),
    3: (18.54, 5.47, -4.35),
}


def rows(d3, d7, d10):
    """Surfaces 1 to 10: radius, thickness, index."""
    return [
        (-282.13, 1.07, 1.78471),  # 1
        (15.76, 8.6, 1.72),
        (-21.16, d3, None),
        (31.07, 8.6, 1.72),
        (-32.54, 2.15, None),  # 5
        (-23.22, 2.15, 1.71736),
        (-32.18, d7, None),
        (-78.89, 1.07, 1.62041),
        (13.01, 4.3, 1.78471),
        (25.66, d10, None),  # 10
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6606203B2/embodiment-2")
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
