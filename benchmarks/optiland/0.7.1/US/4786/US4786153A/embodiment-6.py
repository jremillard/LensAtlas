"""Macro lens, 7 elements, 51.5 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d6, d11, d15
    1: (INF, 4.302, 0.6, 38.5004),
    2: (132.879, 4.823, 2.417, 60.3883),
    3: (79.9281, 4.802, 6.206, 77.09694),
}


def rows(d6, d11, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (40.5017, 3.6069, 1.72916),  # 1
        (1165.0549, 0.135, None),
        (18.9963, 3.1449, 1.7725),
        (29.6782, 1.4, None),
        (90.0652, 1.7, 1.65016),  # 5
        (12.8155, d6, None),
        (INF, 4.0, None),
        (-11.5012, 1.85, 1.80518),
        (-14.3165, 0.15, None),
        (62.8013, 4.0, 1.72916),  # 10
        (-24.7292, d11, None),
        (-118.5352, 1.4, 1.58144),
        (31.9202, 1.6, None),
        (-392.9991, 3.144, 1.58913),
        (-37.28, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4786153A/embodiment-6")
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
