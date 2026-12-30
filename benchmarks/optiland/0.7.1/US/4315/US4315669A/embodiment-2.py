"""Zoom lens, 11 elements, 1 to 1.88 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d10, d22
    1: (1.1943, 1.463793),
    2: (0.5666, 1.73232),
    3: (0.111, 2.097186),
}


def rows(d10, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (3.3277, 0.1357, 1.713),  # 1
        (14.5781, 0.0058, None),
        (3.1014, 0.0581, 1.713),
        (0.7204, 0.2829, None),
        (-17.4817, 0.1357, 1.589),  # 5
        (-2.1, 0.0388, None),
        (-1.8801, 0.0465, 1.7352),
        (1.4365, 0.031, None),
        (1.1545, 0.1357, 1.71736),
        (-40.589, d10, None),  # 10
        (2.3963, 0.1163, 1.62041),
        (-7.0647, 0.0047, None),
        (1.1393, 0.0969, 1.62041),
        (2.3038, 0.0058, None),
        (0.7837, 0.1744, 1.7352),  # 15
        (7.5932, 0.0388, None),
        (-3.7026, 0.0388, 1.7847),
        (0.8025, 0.093, None),
        (2.1128, 0.0388, 1.7847),
        (0.908, 0.0775, None),  # 20
        (4.3097, 0.1163, 1.65016),
        (-0.9599, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4315669A/embodiment-2")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
