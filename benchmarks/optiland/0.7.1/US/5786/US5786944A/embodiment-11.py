"""Zoom lens, 8 elements, 82 to 158 mm, f/4.6 to 5.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d13, d17
    1: (5.454, 16.747, 29.063879),
    2: (15.322, 6.819, 52.073676),
    3: (19.941, 1.0, 75.73268),
}


def rows(d4, d13, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (33.48, 4.3, 1.7425),  # 1
        (-115.645, 0.9, None),
        (-121.066, 1.0, 1.67741),
        (62.78, d4, None),
        (-28.888, 1.0, 1.51009),  # 5
        (-116.093, 9.3, None),
        (-91.771, 2.0, 1.64769),
        (-33.543, 0.5, None),
        (INF, 4.0, None),
        (212.542, 2.63, 1.60881),  # 10
        (-18.976, 0.18, None),
        (-18.425, 0.8, 1.79504),
        (-39.416, d13, None),
        (-30.648, 1.3, 1.7985),
        (-19.102, 0.1, None),  # 15
        (-19.603, 0.8, 1.7545),
        (355.1, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5786944A/embodiment-11")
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
