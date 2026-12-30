"""Projection lens, 13 elements, 0.99936 to 1.0004 mm. Optiland 0.7.1.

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

POSITIONS = {  # object distance, d8, d10, d25
    1: (INF, 0.997, 0.677, 0.01525496),
    2: (75.05, 1.011, 0.653, 0.01554338),
}


def rows(d8, d10, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (1.846, 0.412, 1.713),  # 1
        (4.236, 0.027, None),
        (1.438, 0.124, 1.834),
        (0.897, 0.196, None),
        (1.617, 0.124, 1.834),  # 5
        (0.861, 0.234, None),
        (INF, 0.11, 1.84666),
        (1.196, d8, None),
        (6.172, 0.165, 1.74077),
        (-3.363, d10, None),  # 10
        (INF, 0.192, 1.497),
        (-2.013, 0.772, None),
        (2.801, 0.247, 1.84665),
        (-1.514, 0.096, 1.834),
        (1.514, 0.161, None),  # 15
        (22.87, 0.384, 1.497),
        (-0.774, 0.096, 1.84666),
        (-1.689, 0.298, None),
        (10.512, 0.357, 1.497),
        (-1.476, 0.38, None),  # 20
        (10.512, 0.357, 1.497),
        (-1.476, 0.124, 1.84665),
        (-2.715, 0.768, None),
        (INF, 1.276, 1.51633),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6301058B1/embodiment-3")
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
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_2"] = magnification(lens)
out["f_group1"] = None  # this program cannot calculate it
out["f_group4"] = None  # this program cannot calculate it
print(json.dumps(out))
