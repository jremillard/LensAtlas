"""Zoom lens, 7 elements, 10.23 to 24.5 mm, f/2.8 to 4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.51  # no value depends on it

POSITIONS = {  # d6, d13, d15
    1: (22.483, 0.011, 14.08787),
    2: (12.076, 3.508, 14.08938),
    3: (1.9, 11.699, 14.09166),
}


def rows(d6, d13, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (17.758, 1.2, 1.713),  # 1
        (8.825, 3.1, None),
        (60.676, 1.2, 1.713),
        (14.5, 1.0, None),
        (11.292, 2.4, 1.7552),  # 5
        (19.099, d6, None),
        (INF, 1.2, None),
        (11.12, 3.0, 1.78831),
        (-32.933, 1.6, None),
        (-12.604, 2.7, 1.7552),  # 10
        (10.414, 1.2, None),
        (23.174, 2.9, 1.781),
        (-13.628, d13, None),
        (INF, 7.6, 1.5168),
        (INF, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4993814A/embodiment-14")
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
