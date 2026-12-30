"""Macro lens with image stabilizer, 9 elements, 80 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d8, d15, d19
    1: (INF, 4.0, 12.638, 34.8091),
    2: (210.446, 9.949, 2.131, 63.9789),
    3: (136.557, 26.713, 1.25, 66.9757),
}


def rows(d8, d15, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (102.412, 2.56, 1.5168),  # 1
        (-147.889, 0.12, None),
        (39.486, 4.0, 1.51763),
        (550.264, 0.12, None),
        (17.405, 4.4, 1.6968),  # 5
        (63.806, 0.5, None),
        (69.054, 2.0, 1.74),
        (13.417, d8, None),
        (-95.604, 2.0, 1.6968),
        (30.082, 1.5, None),  # 10
        (21.065, 2.0, 1.84666),
        (22.976, 3.2, None),
        (INF, 3.76, None),
        (-49.039, 2.704, 1.6968),
        (-32.024, d15, None),  # 15
        (-20.453, 2.24, 1.80741),
        (-26.087, 0.12, None),
        (138.473, 3.2, 1.58913),
        (-45.159, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6512633B2/embodiment-8")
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
out["magnification_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_3"] = magnification(lens)
print(json.dumps(out))
