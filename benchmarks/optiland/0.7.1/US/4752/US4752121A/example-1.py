"""Zoom lens, 17 elements, 100 to 383 mm, f/5.6. Optiland 0.7.1.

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

POSITIONS = {  # d8, d13, d18, d28
    1: (12.677, 58.264, 29.021, 74.24793),
    2: (59.776, 35.229, 4.957, 74.321618),
    3: (78.003, 1.087, 20.872, 74.524573),
}


def rows(d8, d13, d18, d28):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (133.12, 7.11, 1.51633),  # 1
        (-906.29, 0.3, None),
        (77.24, 3.04, 1.80518),
        (53.65, 10.41, 1.48749),
        (646.02, 0.49, None),  # 5
        (430.3, 2.53, 1.51633),
        (82.53, 3.73, 1.5927),
        (115.69, d8, None),
        (-388.37, 1.57, 1.6968),
        (53.83, 3.1, None),  # 10
        (-59.4, 1.47, 1.6968),
        (54.26, 3.43, 1.80518),
        (-722.7, d13, None),
        (154.3, 3.73, 1.51633),
        (-77.84, 0.19, None),  # 15
        (-824.64, 4.42, 1.51633),
        (-50.51, 1.67, 1.8061),
        (-189.02, d18, None),
        (38.72, 3.51, 1.61375),
        (74.6, 1.27, None),  # 20
        (50.37, 1.92, 1.80518),
        (26.78, 3.89, 1.62606),
        (65.44, 41.63, None),
        (79.68, 2.92, 1.51633),
        (-141.74, 2.1, None),  # 25
        (-36.61, 1.42, 1.7725),
        (69.94, 4.37, 1.6727),
        (-89.73, d28, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4752121A/example-1")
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
