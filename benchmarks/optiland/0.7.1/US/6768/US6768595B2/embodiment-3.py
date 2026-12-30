"""Zoom projection lens, 1.27 times. Optiland 0.7.1.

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
DISTANCE = 57.48  # of the object

POSITIONS = {  # d6, d12, d15, d17
    1: (0.335, 0.333, 0.088, 0.246),
    2: (0.258, 0.205, 0.172, 0.366),
    3: (0.193, 0.041, 0.256, 0.512),
}


def rows(d6, d12, d15, d17):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (3.399, 0.186, 1.51633),  # 1
        (-5.426, 0.005, None),
        (2.393, 0.047, 1.497),
        (0.733, 0.342, None),
        (-1.099, 0.044, 1.60562),  # 5
        (3.001, d6, None),
        (-3.42, 0.136, 1.804),
        (-1.247, 0.006, None),
        (1.237, 0.147, 1.83481),
        (9.688, 0.363, None),  # 10
        (-11.635, 0.041, 1.51633),
        (1.609, d12, None),
        (1.24, 0.03, 1.834),
        (0.612, 0.187, 1.713),
        (-3.182, d15, None),  # 15
        (2.545, 0.03, 1.78472),
        (0.955, d17, None),
        (-0.604, 0.037, 1.84666),
        (4.172, 0.229, 1.62041),
        (-0.854, 0.005, None),  # 20
        (-253.248, 0.183, 1.804),
        (-1.341, 0.005, None),
        (2.083, 0.162, 1.84666),
        (-11.052, 0.383, None),
        (INF, 0.982, 1.5168),  # 25
        (INF, 0.006220464, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6768595B2/embodiment-3")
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
