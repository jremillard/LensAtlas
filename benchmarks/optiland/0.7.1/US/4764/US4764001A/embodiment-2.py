"""Endoscope objective, 6 elements, 1 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.042  # no value depends on it

POSITIONS = {  # object distance, d5, d10, d12
    1: (14.2045, 0.7102, 0.2273, -0.006503),
    2: (1.53409, 0.1705, 0.767, -0.006539),
}


def rows(d5, d10, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (2.8409, 0.1988, 1.51633),  # 1
        (0.3615, 0.4257, None),
        (INF, 0.1705, None),
        (-1.0429, 0.4372, 1.51633),
        (-0.6563, d5, None),  # 5
        (2.4944, 1.0228, 1.51633),
        (-2.2139, 0.1763, None),
        (1.4502, 1.2104, 1.51633),
        (-0.9766, 0.5683, 1.84666),
        (3.6813, d10, None),  # 10
        (2.7899, 0.4207, 1.51633),
        (INF, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4764001A/embodiment-2")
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
lens = build(table, distance=distance)
out["m_1"] = magnification(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["m_2"] = magnification(lens)
print(json.dumps(out))
