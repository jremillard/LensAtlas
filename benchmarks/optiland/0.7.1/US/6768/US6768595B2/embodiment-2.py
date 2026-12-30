"""Zoom projection lens, 1.3 times. Optiland 0.7.1.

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
DISTANCE = 98.53  # of the object

POSITIONS = {  # d6, d12, d15, d17
    1: (0.469, 0.386, 0.147, 0.306),
    2: (0.398, 0.266, 0.213, 0.432),
    3: (0.331, 0.072, 0.278, 0.626),
}


def rows(d6, d12, d15, d17):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (2.255, 0.255, 1.51633),  # 1
        (-12.731, 0.006, None),
        (1.831, 0.053, 1.58913),
        (0.74, 0.35, None),
        (-1.515, 0.046, 1.72342),  # 5
        (1.784, d6, None),
        (-4.838, 0.148, 1.883),
        (-1.574, 0.006, None),
        (1.349, 0.179, 1.83481),
        (30.617, 0.307, None),  # 10
        (-10.274, 0.042, 1.48749),
        (1.378, d12, None),
        (1.236, 0.031, 1.834),
        (0.623, 0.232, 1.713),
        (-3.246, d15, None),  # 15
        (1.365, 0.031, 1.80518),
        (0.832, d17, None),
        (-0.706, 0.045, 1.84666),
        (2.437, 0.261, 1.603),
        (-1.037, 0.006, None),  # 20
        (6.626, 0.209, 1.804),
        (-1.686, 0.006, None),
        (2.398, 0.185, 1.84666),
        (-17.51, 0.334, None),
        (INF, 1.047, 1.5168),  # 25
        (INF, -0.01110296, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6768595B2/embodiment-2")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
table = rows(*POSITIONS[1])
lens = build(table, distance=DISTANCE)
out["m_1"] = magnification(lens)
table = rows(*POSITIONS[2])
lens = build(table, distance=DISTANCE)
out["m_2"] = magnification(lens)
table = rows(*POSITIONS[3])
lens = build(table, distance=DISTANCE)
out["m_3"] = magnification(lens)
print(json.dumps(out))
