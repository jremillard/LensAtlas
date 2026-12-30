"""Zoom projection lens, 9 elements, 55.65 to 106.85 mm, f/3.13 to 3.89. Optiland 0.7.1.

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

POSITIONS = {  # d8, d18
    1: (89.93, 122.488148),
    2: (36.4, 148.773616),
    3: (12.98, 170.853259),
}


def rows(d8, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (134.72, 5.27, 1.51825),  # 1
        (484.537, 0.2, None),
        (62.211, 2.0, 1.71615),
        (30.785, 13.45, None),
        (-79.625, 2.0, 1.79012),  # 5
        (128.038, 0.2, None),
        (62.813, 9.0, 1.70443),
        (-256.127, d8, None),
        (160.172, 7.78, 1.69979),
        (-91.804, 2.1, None),  # 10
        (-60.358, 3.0, 1.51825),
        (-180.722, 32.28, None),
        (-66.011, 4.0, 1.79191),
        (349.936, 2.49, None),
        (-193.41, 5.68, 1.71615),  # 15
        (-60.54, 0.2, None),
        (213.314, 7.51, 1.71615),
        (-89.905, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5179473A/embodiment-4")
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
