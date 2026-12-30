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
    1: (INF, 4.0, 17.028, 34.7939),
    2: (211.18, 15.413, 12.15, 52.9128),
    3: (131.806, 25.531, 1.25, 75.7572),
}


def rows(d8, d15, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (1613.632, 2.56, 1.51823),  # 1
        (-110.436, 0.12, None),
        (37.306, 4.0, 1.691),
        (251.068, 0.12, None),
        (19.099, 4.4, 1.691),  # 5
        (82.55, 0.248, None),
        (90.814, 2.0, 1.74),
        (14.803, d8, None),
        (-253.693, 2.0, 1.6968),
        (35.206, 1.5, None),  # 10
        (22.956, 2.0, 1.71736),
        (24.469, 3.2, None),
        (INF, 3.76, None),
        (-28.577, 2.704, 1.834),
        (-26.963, d15, None),  # 15
        (-17.856, 2.24, 1.80741),
        (-22.026, 0.12, None),
        (142.052, 3.2, 1.58913),
        (-42.091, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6512633B2/embodiment-10")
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
