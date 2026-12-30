"""Zoom lens, 11 elements, 67 to 194 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d20
    1: (2.28, 40.93, 38.493193),
    2: (26.86, 26.49, 38.49408),
    3: (41.299, 1.912, 38.49428),
}


def rows(d5, d10, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (99.76, 6.5, 1.48749),  # 1
        (-172.313, 0.12, None),
        (109.056, 7.5, 1.50048),
        (-111.769, 2.0, 1.7495),
        (483.543, d5, None),  # 5
        (-844.744, 5.0, 1.78472),
        (-41.023, 1.5, 1.5263),
        (36.139, 5.2, None),
        (-31.94, 1.5, 1.58904),
        (3814.64, d10, None),  # 10
        (52.326, 5.5, 1.61117),
        (-37.502, 2.4, None),
        (-32.724, 2.0, 1.78472),
        (-110.328, 0.37, None),
        (47.639, 4.98, 1.5263),  # 15
        (154.948, 53.84, None),
        (-20.709, 2.21, 1.757),
        (-27.67, 0.15, None),
        (59.052, 5.5, 1.62374),
        (-2279.574, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4623226A/embodiment-4")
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
