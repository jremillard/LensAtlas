"""Projector zoom lens f/1.3, 1.83 times zoom, 7 elements. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d4, d6, d14
    1: (0.124, 2.219, 0.4191),
    2: (1.989, 0.354, 0.4208),
}


def rows(d4, d6, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (3.314, 0.096, 1.689),  # 1
        (2.103, 0.032, None),
        (2.103, 0.225, 1.501),
        (-40.814, d4, None),
        (-12.671, 0.09, 1.651),  # 5
        (2.348, d6, None),
        (1.387, 0.219, 1.603),
        (-6.608, 0.006, None),
        (0.756, 0.312, 1.641),
        (3.491, 0.116, None),  # 10
        (-4.998, 0.38, 1.805),
        (0.405, 0.167, None),
        (0.714, 0.193, 1.788),
        (-1.566, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4118108A/table-f")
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
