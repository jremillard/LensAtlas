"""Telephoto lens, 7 elements, 95.014 to 100 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d7, d10, d12
    1: (INF, 14.36, 24.66, 31.70861),
    2: (1034.6, 19.79, 19.23, 31.70847),
}


def rows(d7, d10, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (81.67, 5.38, 1.6127),  # 1
        (-1606.64, 0.15, None),
        (38.45, 5.4, 1.6127),
        (89.07, 0.15, None),
        (20.33, 4.78, 1.671),  # 5
        (47.84, 1.5, 1.7552),
        (16.42, d7, None),
        (9885.29, 1.28, 1.8052),
        (-58.06, 1.03, 1.6584),
        (29.61, d10, None),  # 10
        (47.11, 4.48, 1.5168),
        (-254.33, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4610514A/embodiment-3")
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
out["m_near"] = magnification(lens)
print(json.dumps(out))
