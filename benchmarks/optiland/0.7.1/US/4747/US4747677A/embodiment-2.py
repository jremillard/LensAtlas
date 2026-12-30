"""Telephoto lens, 5 elements, 1 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # object distance, d6, d8, d10
    1: (INF, 0.2945, 0.0471, 0.348693),
    2: (31.197478, 0.2941, 0.05, 0.383052),
    3: (11.137676, 0.2933, 0.0589, 0.451937),
    4: (6.096816, 0.2914, 0.0648, 0.557505),
}


def rows(d6, d8, d10):
    """Surfaces 1 to 10: radius, thickness, index."""
    return [
        (0.4554, 0.0648, 1.497),  # 1
        (-0.8199, 0.0383, None),
        (-0.601, 0.0221, 1.7995),
        (1.9918, 0.0094, None),
        (0.3461, 0.053, 1.497),  # 5
        (-2.1432, d6, None),
        (-0.2528, 0.0118, 1.4983),
        (0.2091, d8, None),
        (0.3721, 0.0177, 1.6141),
        (-0.5505, d10, None),  # 10
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4747677A/embodiment-2")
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
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_3"] = abs(magnification(lens))
distance, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_4"] = abs(magnification(lens))
print(json.dumps(out))
