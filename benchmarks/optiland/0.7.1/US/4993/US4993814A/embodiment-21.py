"""Zoom lens, 6 elements, 13.2 to 25.7 mm, f/2.8 to 3.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.66  # no value depends on it

POSITIONS = {  # d4, d10, d13
    1: (18.024, 1.5, 5.722676),
    2: (10.338, 3.798, 5.72241),
    3: (1.3, 9.058, 5.72295),
}


def rows(d4, d10, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (49.395, 1.5, 1.713),  # 1
        (10.609, 2.4, None),
        (10.67, 3.1, 1.80518),
        (12.427, d4, None),
        (10.743, 2.9, 1.78831),  # 5
        (-37.274, 1.6, None),
        (-10.945, 1.7, 1.74),
        (11.462, 1.2, None),
        (40.006, 2.6, 1.78831),
        (-10.924, d10, None),  # 10
        (INF, 2.0, None),
        (INF, 15.168, 1.5168),
        (INF, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4993814A/embodiment-21")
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
