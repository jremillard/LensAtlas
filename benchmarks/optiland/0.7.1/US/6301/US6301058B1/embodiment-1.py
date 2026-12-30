"""Projection lens, 14 elements, 0.99489 to 1.0003 mm. Optiland 0.7.1.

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

POSITIONS = {  # object distance, d8, d14, d28
    1: (INF, 1.419, 1.459, 0.3211461),
    2: (73.97, 1.437, 1.435, 0.3208091),
}


def rows(d8, d14, d28):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (3.263, 0.649, 1.713),  # 1
        (8.768, 0.013, None),
        (2.316, 0.112, 1.62041),
        (1.294, 0.519, None),
        (3.567, 0.099, 1.7725),  # 5
        (1.403, 0.469, None),
        (-4.008, 0.079, 1.84666),
        (2.764, d8, None),
        (-63.041, 0.265, 1.713),
        (-2.688, 0.01, None),  # 10
        (3.624, 0.228, 1.84666),
        (-73.945, 0.15, None),
        (-4.782, 0.082, 1.72342),
        (-8.705, d14, None),
        (1.329, 0.066, 1.84666),  # 15
        (1.027, 0.268, 1.48749),
        (-3.739, 0.06, None),
        (1.287, 0.056, 1.5168),
        (0.86, 0.474, None),
        (-1.032, 0.069, 1.84666),  # 20
        (2.471, 0.385, 1.48749),
        (-1.454, 0.01, None),
        (5.158, 0.412, 1.62041),
        (-1.811, 0.019, None),
        (3.683, 0.193, 1.84666),  # 25
        (INF, 0.231, None),
        (INF, 1.412, 1.51633),
        (INF, d28, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6301058B1/embodiment-1")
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
