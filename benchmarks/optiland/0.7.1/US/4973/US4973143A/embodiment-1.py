"""Zoom lens, 8 elements, 7.5 to 21 mm, f/2.8 to 3.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.39  # no value depends on it

POSITIONS = {  # d6, d7, d17
    1: (35.067, 9.63, 8.494197),
    2: (14.039, 6.71, 11.41399),
    3: (2.0, 1.0, 17.12388),
}


def rows(d6, d7, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (23.0634, 2.0, 1.6968),  # 1
        (12.4405, 5.0, None),
        (296.6035, 1.2, 1.6968),
        (19.3348, 1.1585, None),
        (14.887, 3.0, 1.6727),  # 5
        (28.1741, d6, None),
        (INF, d7, None),
        (10.7625, 8.9766, 1.6968),
        (-499.0286, 0.7432, None),
        (-12.4986, 0.9165, 1.72825),  # 10
        (-31.3845, 2.9753, None),
        (75.6562, 1.6403, 1.72825),
        (8.7092, 1.0, None),
        (60.7969, 2.0, 1.6968),
        (-24.9633, 0.1583, None),  # 15
        (9.9638, 6.2952, 1.6968),
        (60.0, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4973143A/embodiment-1")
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
