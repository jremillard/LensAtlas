"""Zoom lens, 8 elements, 111.6 to 117 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d6, d9, d14
    1: (INF, 6.06, 16.84, 78.72268),
    2: (5894.25, 7.03, 15.87, 78.72268),
    3: (859.17, 13.26, 9.64, 78.72269),
}


def rows(d6, d9, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (126.294, 6.8, 1.43875),  # 1
        (-126.294, 2.11, None),
        (43.641, 9.3, 1.618),
        (-259.602, 0.52, None),
        (-171.674, 2.76, 1.64831),  # 5
        (87.189, d6, None),
        (-99.555, 4.2, 1.84666),
        (-49.411, 2.0, 1.51742),
        (36.085, d9, None),
        (-59.794, 1.5, 1.69895),  # 10
        (103.384, 5.63, 1.804),
        (-73.112, 0.2, None),
        (-482.842, 4.14, 1.804),
        (-75.925, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6532342B2/embodiment-4")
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
