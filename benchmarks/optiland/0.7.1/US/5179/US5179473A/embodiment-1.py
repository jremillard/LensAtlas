"""Zoom projection lens, 7 elements, 67.38 to 121.29 mm, f/4.04 to 5.08. Optiland 0.7.1.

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
    1: (51.38, 123.034834),
    2: (18.79, 147.176065),
    3: (0.69, 171.306297),
}


def rows(d6, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (53.879, 2.4, 1.71615),  # 1
        (29.878, 11.04, None),
        (-79.012, 2.0, 1.72341),
        (98.533, 0.5, None),
        (57.102, 3.99, 1.70443),  # 5
        (-222.256, d6, None),
        (68.177, 5.6, 1.69979),
        (544.458, 27.1, None),
        (-38.566, 4.5, 1.76859),
        (260.4, 1.33, None),  # 10
        (-348.41, 6.66, 1.72341),
        (-47.202, 0.15, None),
        (249.344, 8.26, 1.71615),
        (-78.072, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5179473A/embodiment-1")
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
