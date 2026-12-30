"""Zoom lens, 17 elements, 28.6 to 131 mm, f/4 to 4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d13, d19, d31
    1: (0.54, 16.36, 21.52, 39.146478),
    2: (6.15, 13.81, 18.47, 44.295323),
    3: (15.07, 10.03, 13.31, 53.096916),
    4: (30.38, 3.69, 4.36, 68.150775),
    5: (34.2, 1.72, 2.51, 71.270659),
}


def rows(d6, d13, d19, d31):
    """Surfaces 1 to 31: radius, thickness, index."""
    return [
        (600.64, 1.5, 1.86074),  # 1
        (90.92, 2.0, None),
        (150.49, 7.0, 1.77279),
        (-150.92, 0.1, None),
        (43.22, 5.2, 1.713),  # 5
        (114.31, d6, None),
        (74.67, 1.0, 1.80411),
        (17.66, 6.0, None),
        (-30.77, 1.0, 1.80411),
        (77.0, 1.0, None),  # 10
        (33.84, 5.0, 1.80518),
        (-29.81, 1.0, 1.80411),
        (49.37, d13, None),
        (50.41, 4.5, 1.5168),
        (-22.66, 0.5, None),  # 15
        (-19.65, 1.2, 1.80518),
        (-30.15, 0.1, None),
        (33.59, 2.3, 1.62041),
        (53.22, d19, None),
        (113.55, 1.3, 1.76684),  # 20
        (49.56, 4.2, 1.5168),
        (-118.75, 0.1, None),
        (27.26, 4.5, 1.62041),
        (INF, 3.0, None),
        (-87.48, 1.0, 1.77279),  # 25
        (28.7, 4.2, None),
        (-183.63, 3.4, 1.62041),
        (-35.6, 0.1, None),
        (66.14, 8.0, 1.5168),
        (-21.71, 1.0, 1.79631),  # 30
        (-89.45, d31, None),  # 31
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4657351A/embodiment-3")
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
print(json.dumps(out))
