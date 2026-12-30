"""Macro lens, 8 elements, 51.5 mm, f/2.83. Optiland 0.7.1.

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

POSITIONS = {  # object distance, d6, d12, d16
    1: (INF, 3.6, 0.727, 38.49969),
    2: (136.063, 7.52, 2.496, 60.72309),
    3: (81.2467, 7.32, 6.935, 77.42083),
}


def rows(d6, d12, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (70.3184, 2.5451, 1.717),  # 1
        (-153.3443, 0.135, None),
        (19.1789, 3.15, 1.7859),
        (34.3091, 0.68, None),
        (83.1414, 1.299, 1.60342),  # 5
        (15.439, d6, None),
        (INF, 3.3, None),
        (-16.4628, 2.5017, 1.7552),
        (-155.476, 5.0909, 1.7725),
        (-20.4045, 0.165, None),  # 10
        (48.3531, 3.1648, 1.713),
        (-99.7993, d12, None),
        (153.8758, 1.59, 1.60729),
        (30.8977, 1.83, None),
        (171.8386, 2.6597, 1.60342),  # 15
        (-135.5035, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4786153A/embodiment-2")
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
