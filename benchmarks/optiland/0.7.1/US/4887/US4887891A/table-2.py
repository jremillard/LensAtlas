"""Zoom lens for a microfilm reader, 25.7 to 33.5 mm, F/2.8 to F/3.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d10, d16
    1: (1321.9, 2.64, 16.8868),
    2: (1295.0, 5.471, 10.3301),
    3: (1312.4, 8.314, 5.2814),
}


def rows(d10, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (22.26, 3.5, 1.807),  # 1
        (-158.905, 0.1, None),
        (INF, 1.9, None),
        (-14.947, 1.835, 1.683),
        (28.437, 2.5, None),  # 5
        (-83.468, 2.5, 1.708),
        (-15.99, 0.1, None),
        (41.979, 0.7, 1.67339),
        (13.808, 2.446, 1.6589),
        (-30.793, d10, None),  # 10
        (-24.481, 1.8, 1.80518),
        (-16.348, 3.032, None),
        (-14.624, 1.118, 1.717),
        (15.297, 0.465, None),
        (15.52, 2.11, 1.671),  # 15
        (571.271, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4887891A/table-2")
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
lens = build(table, distance=distance)
out["m_1"] = magnification(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["m_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
lens = build(table, distance=distance)
out["m_3"] = magnification(lens)
print(json.dumps(out))
