"""Zoom lens, 7 elements, 36 to 68.5 mm, f/4.1. Optiland 0.7.1.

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

POSITIONS = {  # d6, d14
    1: (39.031, 41.061815),
    2: (4.243, 60.821163),
}


def rows(d6, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (103.259, 1.98, 1.744),  # 1
        (27.613, 4.316, None),
        (61.861, 1.88, 1.7495),
        (30.868, 2.886, None),
        (29.874, 5.415, 1.76182),  # 5
        (72.468, d6, None),
        (39.784, 3.505, 1.72),
        (-131.754, 0.1, None),
        (21.7, 5.038, 1.66892),
        (238.059, 0.589, None),  # 10
        (-195.355, 6.04, 1.80518),
        (16.599, 6.228, None),
        (-217.297, 2.239, 1.58144),
        (-33.02, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4792215A/example-2")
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
