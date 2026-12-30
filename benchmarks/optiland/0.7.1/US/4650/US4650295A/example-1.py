"""Zoom lens, 12 elements, 301.07 to 224.609 mm, f/16. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d6, d16, d22
    1: (565.788, 1.484, 1.484, 565.787042),
    2: (762.962, 5.184, 5.184, 362.064926),
    3: (856.666, 11.184, 11.184, 256.894307),
}


def rows(d6, d16, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (70.375, 2.5, 1.49782),  # 1
        (35.95, 7.0, None),
        (565.724, 3.0, 1.6228),
        (121.289, 0.1, None),
        (48.665, 3.8, 1.64831),  # 5
        (72.048, d6, None),
        (65.77, 5.0, 1.62041),
        (INF, 0.1, None),
        (41.913, 5.0, 1.53996),
        (2425.39, 3.0, 1.67163),  # 10
        (41.871, 25.66, None),
        (-41.871, 3.0, 1.67163),
        (-2425.39, 5.0, 1.53996),
        (-41.913, 0.1, None),
        (INF, 5.0, 1.62041),  # 15
        (-65.77, d16, None),
        (-72.048, 3.8, 1.64831),
        (-48.665, 0.1, None),
        (-121.289, 3.0, 1.6228),
        (-565.724, 7.0, None),  # 20
        (-35.95, 2.5, 1.49782),
        (-70.375, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4650295A/example-1")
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
lens = build(table, distance=distance)
out["m_1"] = abs(magnification(lens))
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_2"] = abs(magnification(lens))
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
lens = build(table, distance=distance)
out["m_3"] = abs(magnification(lens))
print(json.dumps(out))
