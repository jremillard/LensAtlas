"""Zoom relay lens for a display worn on the head, 1.0 and 0.5 times, 10 elements. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 0.665  # of the object

POSITIONS = {  # d2, d10, d18, d20
    1: (20.13, 7.33, 20.13, 0.6650518),
    2: (33.29, 0.76, 13.55, 0.6631078),
}


def rows(d2, d10, d18, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (INF, 1.92, 1.60311),  # 1
        (-28.949, d2, None),
        (-5.368, 2.4, 1.64769),
        (-6.268, 0.1, None),
        (7.847, 1.96, 1.7725),  # 5
        (-21.342, 0.16, None),
        (-15.623, 0.67, 1.64769),
        (5.669, 0.44, None),
        (8.438, 0.95, 1.7725),
        (14.849, d10, None),  # 10
        (-14.849, 0.95, 1.7725),
        (-8.438, 0.44, None),
        (-5.669, 0.67, 1.64769),
        (15.623, 0.16, None),
        (21.342, 1.96, 1.7725),  # 15
        (-7.847, 0.1, None),
        (6.268, 2.4, 1.64769),
        (5.368, d18, None),
        (28.949, 1.92, 1.60311),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6188521B1/example-1")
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
out["magnification_1"] = magnification(lens)
table = rows(*POSITIONS[2])
lens = build(table, distance=DISTANCE)
out["magnification_2"] = magnification(lens)
print(json.dumps(out))
