"""Camera lens, 8 elements, 100 mm, f/2.83. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d8, d12, d16
    1: (INF, 5.4, 24.0, 41.555748),
    2: (267.0, 17.54, 11.86, 77.261973),
    3: (170.8, 28.31, 1.09, 113.165775),
}


def rows(d8, d12, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (-760.653, 3.2, 1.5168),  # 1
        (-118.661, 0.15, None),
        (39.369, 5.0, 1.691),
        (145.979, 0.15, None),
        (26.674, 5.51, 1.691),  # 5
        (74.864, 0.32, None),
        (93.138, 2.5, 1.74),
        (20.313, d8, None),
        (180.278, 2.5, 1.6968),
        (52.453, 7.9, None),  # 10
        (-25.304, 3.5, 1.834),
        (-25.989, d12, None),
        (-25.76, 3.5, 1.80741),
        (-31.441, 0.15, None),
        (113.66, 4.0, 1.5168),  # 15
        (-81.253, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4764000A/embodiment-9")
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
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["m_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
lens = build(table, distance=distance)
out["m_3"] = magnification(lens)
print(json.dumps(out))
