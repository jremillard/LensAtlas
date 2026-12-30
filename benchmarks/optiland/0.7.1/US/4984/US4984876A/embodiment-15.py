"""Zoom lens, 8 elements, 25 to 12.3 mm, f/1.63. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.61  # no value depends on it

POSITIONS = {  # d3, d6, d17
    1: (15.027, 2.9, 1.281833),
    2: (8.862, 12.67, 1.281682),
    3: (1.5, 18.41, 1.281635),
}


def rows(d3, d6, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (37.41, 1.3, 1.80518),  # 1
        (20.361, 3.8, 1.691),
        (-218.664, d3, None),
        (-39.715, 1.0, 1.6975),
        (8.436, 2.9, 1.80518),  # 5
        (18.078, d6, None),
        (INF, 1.5, None),
        (94.84, 2.1, 1.7725),
        (-27.124, 0.1, None),
        (9.372, 2.9, 1.7725),  # 10
        (956.7, 0.5, None),
        (-42.35, 3.9, 1.80518),
        (7.258, 1.4, None),
        (39.904, 3.4, 1.78831),
        (-14.918, 2.0, None),  # 15
        (INF, 8.6, 1.5168),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4984876A/embodiment-15")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
