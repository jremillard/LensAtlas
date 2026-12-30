"""Zoom projection lens, 7 elements, 65.02 to 130.06 mm, f/4.05 to 5.59. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d14
    1: (61.7, 130.059129),
    2: (20.44, 155.712083),
    3: (-0.19, 181.362867),
}


def rows(d6, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (48.514, 2.4, 1.71615),  # 1
        (30.056, 10.5, None),
        (-76.715, 2.0, 1.72341),
        (88.606, 0.5, None),
        (56.527, 4.47, 1.70443),  # 5
        (-206.284, d6, None),
        (65.024, 6.8, 1.69979),
        (-608.465, 3.78, None),
        (-45.59, 16.51, 1.76859),
        (190.642, 1.64, None),  # 10
        (-249.375, 6.72, 1.72341),
        (-51.727, 0.15, None),
        (-5091.715, 3.57, 1.71615),
        (-79.922, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5179473A/embodiment-5")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
