"""Zoom lens, 8 elements, 36 to 67.9 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d16
    1: (51.81, 40.394315),
    2: (0.97, 59.459021),
}


def rows(d6, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (75.212, 2.27, 1.71736),  # 1
        (28.319, 9.57, None),
        (-166.359, 1.61, 1.77251),
        (100.97, 2.72, None),
        (52.881, 5.56, 1.78471),  # 5
        (883.234, d6, None),
        (102.616, 4.06, 1.617),
        (-110.285, 0.1, None),
        (25.653, 6.85, 1.62299),
        (308.903, 5.81, None),  # 10
        (-71.429, 5.92, 1.71736),
        (23.314, 4.0, None),
        (110.651, 7.99, 1.713),
        (-23.289, 1.27, None),
        (-21.858, 1.5, 1.744),  # 15
        (-40.239, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4607918A/embodiment-1")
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
