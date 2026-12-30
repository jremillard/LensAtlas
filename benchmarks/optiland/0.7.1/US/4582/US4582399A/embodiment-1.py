"""Zoom lens, 12 elements, 76 to 146 mm, f/3.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d5, d10, d13, d22
    1: (INF, 2.202, 24.862, 8.787, 48.18337),
    2: (3755.0, 5.621, 24.862, 8.787, 48.18335),
    3: (INF, 30.288, 0.603, 4.959, 48.18411),
    4: (7502.5, 31.974, 0.603, 4.959, 48.18412),
}


def rows(d5, d10, d13, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (114.4266, 6.5, 1.62041),  # 1
        (-114.0061, 2.5, 1.80518),
        (-503.991, 0.2, None),
        (143.0552, 4.0, 1.48749),
        (-1820.1154, d5, None),  # 5
        (-131.4978, 4.0, 1.80518),
        (-45.0313, 1.7, 1.48749),
        (55.4949, 4.0, None),
        (-44.459, 1.4, 1.56873),
        (145.6729, d10, None),  # 10
        (156.1381, 6.5, 1.5725),
        (-26.4575, 2.0, 1.71736),
        (-61.9129, d13, None),
        (INF, 1.5, None),
        (25.2207, 5.9, 1.48749),  # 15
        (4203.7771, 1.5512, None),
        (-626.0682, 2.1369, 1.834),
        (135.8456, 21.1918, None),
        (77.2753, 3.2, 1.65016),
        (-149.1128, 5.0, None),  # 20
        (-20.9916, 1.9866, 1.7725),
        (-45.9368, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4582399A/embodiment-1")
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
out["m_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
distance, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_4"] = magnification(lens)
print(json.dumps(out))
