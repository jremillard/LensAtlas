"""Projection lens, 13 elements, 1.0029 to 1.003 mm. Optiland 0.7.1.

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

POSITIONS = {  # object distance, d8, d10, d15, d25
    1: (INF, 0.354, 0.929, 0.224, -0.0232235),
    2: (75.105, 0.37, 0.91, 0.227, -0.02228841),
}


def rows(d8, d10, d15, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (2.189, 0.437, 1.713),  # 1
        (5.223, 0.044, None),
        (1.517, 0.217, 1.834),
        (0.928, 0.227, None),
        (1.786, 0.165, 1.834),  # 5
        (0.867, 0.232, None),
        (-24.58, 0.136, 1.84665),
        (1.211, d8, None),
        (INF, 0.21, 1.84665),
        (-2.622, d10, None),  # 10
        (INF, 0.274, 1.497),
        (-1.437, 0.835, None),
        (2.321, 0.255, 1.84665),
        (-1.582, 0.158, 1.834),
        (1.582, d15, None),  # 15
        (-18.802, 0.355, 1.497),
        (-0.9, 0.149, 1.84665),
        (-1.791, 0.182, None),
        (3.342, 0.432, 1.497),
        (-1.788, 0.004, None),  # 20
        (5.712, 0.373, 1.497),
        (-1.535, 0.166, 1.84665),
        (-3.988, 0.748, None),
        (INF, 1.321, 1.51633),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6301058B1/embodiment-2")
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
