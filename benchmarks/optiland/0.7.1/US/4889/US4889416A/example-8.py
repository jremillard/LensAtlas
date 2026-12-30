"""Zoom lens, 10 elements, 20.32 to 30.536 mm, f/2.1 to 3.2. Optiland 0.7.1.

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

POSITIONS = {  # d6, d19
    1: (16.165, 9.429229),
    2: (0.283, 15.81137),
}


def rows(d6, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (297.398, 1.5, 1.83481),  # 1
        (23.789, 6.298, None),
        (30.171, 2.404, 1.80518),
        (153.854, 0.784, None),
        (-83.71, 2.0, 1.744),  # 5
        (126.205, d6, None),
        (728.275, 2.0, 1.8061),
        (-46.157, 0.395, None),
        (31.647, 2.031, 1.834),
        (82.118, 0.2, None),  # 10
        (16.752, 5.304, 1.7859),
        (-29.718, 1.4, 1.84666),
        (16.103, 6.412, None),
        (30.185, 1.81, 1.78472),
        (12.955, 4.425, None),  # 15
        (20.482, 5.959, 1.834),
        (-35.103, 1.987, None),
        (-22.792, 2.0, 1.69895),
        (-107.339, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4889416A/example-8")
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
