"""Zoom lens, 8 elements, 36 to 68.8 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d15
    1: (33.896, 44.329007),
    2: (12.893, 54.814753),
    3: (0.776, 66.375842),
}


def rows(d6, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (42.822, 2.2, 1.78797),  # 1
        (22.785, 8.9, None),
        (-156.923, 1.4, 1.79631),
        (48.909, 2.1, None),
        (39.642, 4.7, 1.79504),  # 5
        (784.953, d6, None),
        (37.062, 3.8, 1.77279),
        (1390.521, 0.1, None),
        (27.353, 6.9, 1.713),
        (-150.0, 1.7, 1.86074),  # 10
        (62.072, 3.9, None),
        (-111.135, 2.7, 1.80368),
        (20.404, 3.1, None),
        (49.528, 3.9, 1.66755),
        (-36.085, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4770509A/embodiment-5")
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
