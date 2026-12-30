"""Endoscope objective, 5 elements, focused by moving elements 3 to 5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.049  # no value depends on it

POSITIONS = {  # object distance, d5, d10, d11
    1: (10.5965, 0.5616, 1.3827, -4.47548e-05),
    2: (1.56986, 0.1682, 1.776, -5.23766e-05),
    3: (1.2755, 0.077, 1.8673, -0.0001271181),
}


def rows(d5, d10, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (2.7033, 0.2747, 1.51633),  # 1
        (0.5675, 0.9851, None),
        (INF, 0.1688, None),
        (-2.7559, 0.471, 1.6968),
        (-1.3991, d5, None),  # 5
        (7.7147, 0.471, 1.6968),
        (-2.2877, 0.0784, None),
        (3.0546, 0.7849, 1.6968),
        (-1.1111, 0.2747, 1.78472),
        (16.9937, d10, None),  # 10
        (INF, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4764001A/comparison-us4059344")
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_1"] = magnification(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_3"] = magnification(lens)
print(json.dumps(out))
