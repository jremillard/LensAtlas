"""Wide-angle lens, 7 elements, 100 mm, f/2.8. Optiland 0.7.1.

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

POSITIONS = {  # object distance, d8, d14
    1: (INF, 24.47, 102.740778),
    2: (2025.548916, 24.27, 107.918992),
}


def rows(d8, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (76.934, 4.19, 1.713),  # 1
        (42.214, 35.35, None),
        (-74.792, 4.97, 1.80518),
        (-307.031, 1.31, None),
        (-2728.818, 12.63, 1.7725),  # 5
        (-83.032, 0.39, None),
        (62.031, 11.77, 1.69895),
        (362.773, d8, None),
        (-259.213, 9.16, 1.80518),
        (60.923, 3.06, None),  # 10
        (216.224, 6.8, 1.7725),
        (-73.142, 0.26, None),
        (44.173, 7.19, 1.6779),
        (46.649, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4747676A/example-4")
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
radius, thickness, index = table[0]
out["f_element1"] = focal_length(build([(radius, thickness, index), (table[1][0], 0.0, None)]))
lens = build(table)
out["f_1"] = focal_length(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_2"] = abs(magnification(lens))
print(json.dumps(out))
