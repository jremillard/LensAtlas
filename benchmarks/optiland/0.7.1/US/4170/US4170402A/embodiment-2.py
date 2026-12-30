"""Zoom lens, 11 elements, 1 to 1.587 mm. Optiland 0.7.1.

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

POSITIONS = {  # d6, d11, d20
    1: (1.3174, 0.0237, 1.510315),
    2: (0.3328, 0.0786, 1.984642),
}


def rows(d6, d11, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (5.6713, 0.0814, 1.72),  # 1
        (1.1523, 0.3255, None),
        (-24.6163, 0.1546, 1.80518),
        (-2.0972, 0.0081, None),
        (-2.2618, 0.061, 1.50137),  # 5
        (2.7085, d6, None),
        (3.2343, 0.0814, 1.72),
        (0.7385, 0.3836, 1.6485),
        (-1.4136, 0.0765, None),
        (1.3889, 0.0651, 1.72342),  # 10
        (0.661, d11, None),
        (0.6548, 0.1111, 1.804),
        (7.0504, 0.0598, None),
        (-0.9411, 0.0468, 1.744),
        (0.8609, 0.3999, 1.66998),  # 15
        (-0.9236, 0.05, None),
        (6.3609, 0.0614, 1.78472),
        (0.8373, 0.0618, None),
        (-48.3564, 0.0822, 1.58913),
        (-1.0554, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4170402A/embodiment-2")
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
out["f_I"] = focal_length(build(table[0:6]))
out["f_III"] = focal_length(build(table[11:20]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
