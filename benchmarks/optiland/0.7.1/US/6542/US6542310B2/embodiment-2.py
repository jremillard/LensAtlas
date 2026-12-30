"""Zoom projection lens, 18 elements, 0.7 to 0.96 mm, f/2.7 to 3.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 21  # not given in the patent
EPD = 0.035  # no value depends on it

POSITIONS = {  # d16, d20, d23, d25, d36
    1: (0.491, 1.14, 0.292, 0.277, 0.3092269),
    2: (0.249, 0.755, 0.726, 0.47, 0.3053253),
}


def rows(d16, d20, d23, d25, d36):
    """Surfaces 1 to 36: radius, thickness, index."""
    return [
        (4.081, 0.25, 1.52033),  # 1
        (19.789, 0.031, None),
        (3.417, 0.156, 1.80811),
        (1.202, 0.438, None),
        (-7.628, 0.125, 1.81078),  # 5
        (1.581, 0.234, 1.85504),
        (10.496, 0.5, None),
        (1.648, 0.302, 1.48915),
        (-2.753, 0.156, 1.85504),
        (-4.91, 0.031, None),  # 10
        (3.881, 0.203, 1.51872),
        (-3.881, 0.046, None),
        (6.608, 0.062, 1.51872),
        (0.96, 0.256, None),
        (-1.249, 0.053, 1.51872),  # 15
        (1.538, d16, None),
        (INF, 0.138, 1.77621),
        (-1.791, 0.006, None),
        (1.514, 0.103, 1.70557),
        (2.633, d20, None),  # 20
        (3.952, 0.041, 1.69417),
        (0.928, 0.127, 1.77621),
        (-3.463, d23, None),
        (1.295, 0.044, 1.81264),
        (0.863, d25, None),  # 25
        (-0.535, 0.059, 1.85504),
        (-1.359, 0.197, 1.71615),
        (-0.705, 0.006, None),
        (9.248, 0.177, 1.71615),
        (-1.753, 0.314, None),  # 30
        (2.803, 0.132, 1.81264),
        (-22.951, 0.0, None),
        (INF, 0.719, 1.51825),
        (INF, 0.084, None),
        (INF, 0.094, 1.51825),  # 35
        (INF, d36, None),  # 36
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6542310B2/embodiment-2")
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
