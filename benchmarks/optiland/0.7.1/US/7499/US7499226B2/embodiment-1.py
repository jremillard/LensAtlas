"""Magnifying endoscope objective, 9 elements, 1.758 to 2.024 mm, f/7 to 7.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.088  # no value depends on it

POSITIONS = {  # object distance, d9, d13
    1: (16.0, 0.16, 2.56),
    2: (3.38, 1.06, 1.66),
    3: (2.0, 1.72, 1.0),
}


def rows(d9, d13):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (INF, 0.36, 1.883),  # 1
        (1.297, 0.73, None),
        (INF, 0.62, 1.514),
        (INF, 1.13, None),
        (-8.3111, 0.88, 1.48749),  # 5
        (-1.98, 0.01, None),
        (3.24, 1.2, 1.51633),
        (-2.332, 0.24, 2.0033),
        (-4.319, d9, None),
        (INF, 0.02, None),  # 10
        (INF, 0.28, 1.48749),
        (1.257, 0.52, 1.5927),
        (1.927, d13, None),
        (4.593, 1.08, 1.48749),
        (-5.372, 0.02, None),  # 15
        (3.767, 1.19, 1.51633),
        (-4.774, 0.42, 1.92286),
        (52.579, 0.29, None),
        (INF, 0.4, 1.52287),
        (INF, 0.56, None),  # 20
        (INF, 2.75, 1.51633),
        (INF, 0.0, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7499226B2/embodiment-1")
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
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_3"] = magnification(lens)
print(json.dumps(out))
