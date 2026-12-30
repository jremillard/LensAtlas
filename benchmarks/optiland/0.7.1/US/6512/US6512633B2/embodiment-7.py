"""Macro lens with image stabilizer, 7 elements, 40 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d6, d12, d14
    1: (INF, 2.486, 0.388, 31.2759),
    2: (107.13, 6.191, 6.5, 43.7693),
    3: (64.8428, 6.81, 16.03, 52.4905),
}


def rows(d6, d12, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (208.559, 1.864, 1.72),  # 1
        (-96.372, 0.117, None),
        (16.39, 2.33, 1.7725),
        (49.174, 0.621, None),
        (110.993, 2.641, 1.60342),  # 5
        (13.248, d6, None),
        (INF, 2.486, None),
        (-11.707, 2.019, 1.67339),
        (-40.328, 2.68, 1.713),
        (-15.2, 0.117, None),  # 10
        (207.65, 2.563, 1.7725),
        (-37.081, d12, None),
        (25.091, 1.398, 1.5168),
        (21.175, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6512633B2/embodiment-7")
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
