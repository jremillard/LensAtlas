"""Macro lens, 7 elements, 100 mm, f/2.8. Optiland 0.7.1.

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

POSITIONS = {  # object distance, d9, d13
    1: (INF, 3.594, 81.718423),
    2: (125.176563, 27.211, 152.573163),
}


def rows(d9, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (76.873, 9.75, 1.49782),  # 1
        (43.477, 13.732, None),
        (62.722, 8.014, 1.8074),
        (-215.387, 7.954, None),
        (-71.67, 2.923, 1.61293),  # 5
        (54.69, 8.295, None),
        (120.916, 2.925, 1.80518),
        (41.135, 18.511, 1.816),
        (-71.21, d9, None),
        (-302.246, 2.923, 1.8044),  # 10
        (74.911, 16.856, None),
        (173.055, 10.392, 1.734),
        (-97.273, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4772108A/example-2")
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


def focal_length(lens):
    return value(lens.paraxial.f2())


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_2"] = abs(magnification(lens))
print(json.dumps(out))
