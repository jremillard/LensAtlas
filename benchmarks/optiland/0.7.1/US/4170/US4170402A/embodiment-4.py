"""Zoom lens, 11 elements, 1 to 1.456 mm. Optiland 0.7.1.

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

POSITIONS = {  # d5, d10, d19
    1: (1.1828, 0.0322, 1.530558),
    2: (0.4084, 0.0846, 1.932922),
}


def rows(d5, d10, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (2.7119, 0.0817, 1.713),  # 1
        (1.2463, 0.3876, None),
        (-37.0068, 0.2185, 1.80518),
        (-2.6686, 0.0613, 1.50137),
        (1.3744, d5, None),  # 5
        (3.0705, 0.4624, 1.68893),
        (0.9025, 0.364, 1.6516),
        (-1.6293, 0.0041, None),
        (1.3059, 0.0874, 1.72342),
        (0.6312, d10, None),  # 10
        (0.6471, 0.1144, 1.7859),
        (3.6198, 0.0609, None),
        (-1.0349, 0.0408, 1.697),
        (1.8342, 0.2749, 1.64769),
        (-1.2644, 0.1156, None),  # 15
        (4.3007, 0.0613, 1.78472),
        (0.9236, 0.0613, None),
        (-10.0803, 0.1021, 1.618),
        (-0.8906, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4170402A/embodiment-4")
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["f_I"] = focal_length(build(table[0:5]))
out["f_II"] = focal_length(build(table[5:10]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["f_III"] = None  # this program cannot calculate it
print(json.dumps(out))
