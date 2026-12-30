"""Zoom lens, 10 elements, 102.58 to 193 mm. Optiland 0.7.1.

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

POSITIONS = {  # d3, d8, d11, d17
    1: (6.698, 36.823, 14.306, 95.217679),
    2: (27.773, 15.749, 35.38, 94.98312),
    3: (42.908, 0.613, 50.515, 94.999328),
}


def rows(d3, d8, d11, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (89.93, 2.49, 1.64769),  # 1
        (47.682, 6.74, 1.6516),
        (231.179, d3, None),
        (-266.0, 1.58, 1.51633),
        (74.861, 5.23, None),  # 5
        (-51.543, 1.58, 1.691),
        (129.457, 4.88, 1.68893),
        (-84.447, d8, None),
        (157.408, 1.51, 1.7847),
        (48.608, 7.36, 1.72),  # 10
        (-91.938, d11, None),
        (57.692, 5.19, 1.6968),
        (171.955, 8.55, None),
        (-131.619, 3.11, 1.57501),
        (68.064, 8.8, None),  # 15
        (1663.829, 5.19, 1.67),
        (-124.903, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4377325A/embodiment-4")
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
