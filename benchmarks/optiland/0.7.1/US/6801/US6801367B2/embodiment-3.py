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
DISTANCE = 75.39  # of the object

POSITIONS = {  # d6, d11, d14, d16, d21
    1: (0.411, 0.869, 0.113, 0.048, 0.041),
    2: (0.313, 0.265, 0.794, 0.078, 0.032),
    3: (0.186, 0.113, 0.752, 0.377, 0.053),
}


def rows(d6, d11, d14, d16, d21):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (3.351, 0.226, 1.713),  # 1
        (-227.505, 0.006, None),
        (2.674, 0.071, 1.497),
        (0.779, 0.455, None),
        (-1.697, 0.055, 1.80518),  # 5
        (2.288, d6, None),
        (440.723, 0.055, 1.84666),
        (1.852, 0.326, 1.8061),
        (-2.198, 0.093, None),
        (3.281, 0.205, 1.84666),  # 10
        (-4.0, d11, None),
        (-28.982, 0.211, 1.8061),
        (-1.403, 0.053, 1.68893),
        (-13.33, d14, None),
        (-13.091, 0.103, 1.68893),  # 15
        (-2.037, d16, None),
        (1.344, 0.038, 1.51633),
        (0.842, 0.242, None),
        (-0.765, 0.047, 1.80518),
        (1.505, 0.361, 1.62041),  # 20
        (-1.193, d21, None),
        (3.851, 0.364, 1.62041),
        (-1.644, 0.006, None),
        (2.884, 0.236, 1.713),
        (-16.751, 0.291, None),  # 25
        (INF, 1.228, 1.5168),
        (INF, 0.002070954, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6801367B2/embodiment-3")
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
