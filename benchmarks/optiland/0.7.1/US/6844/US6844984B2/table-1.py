"""Zoom projection lens for a picture chip, 19.2 to 22.3 mm, F/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.96  # no value depends on it

POSITIONS = {  # d6, d14
    1: (4.65, 14.01),
    2: (2.12, 16.56),
}


def rows(d6, d14):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (40.1, 1.5, 1.70557),  # 1
        (12.68, 5.81, None),
        (17.7, 2.76, 1.79192),
        (29.64, 1.62, None),
        (-114.59, 2.02, 1.59143),  # 5
        (48.35, d6, None),
        (13.63, 2.8, 1.80642),
        (36.78, 2.09, 1.73429),
        (9.86, 1.08, None),
        (21.13, 2.41, 1.80811),  # 10
        (-56.23, 0.11, None),
        (11.55, 3.9, 1.80811),
        (-13.63, 1.18, 1.67765),
        (8.29, d14, None),
        (28.18, 7.17, 1.6734),  # 15
        (-113.02, 4.3, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6844984B2/table-1")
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
print(json.dumps(out))
