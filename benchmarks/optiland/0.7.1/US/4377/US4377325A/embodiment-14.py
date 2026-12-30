"""Zoom lens, 9 elements, 102.43 to 193 mm. Optiland 0.7.1.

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

POSITIONS = {  # d3, d6, d9, d15
    1: (6.883, 41.409, 3.978, 105.199487),
    2: (27.205, 21.087, 24.3, 105.109184),
    3: (41.8, 6.492, 38.895, 104.978052),
}


def rows(d3, d6, d9, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (112.359, 8.12, 1.6935),  # 1
        (-112.0, 2.54, 1.68893),
        (452.529, d3, None),
        (-93.072, 2.01, 1.72),
        (30.606, 5.29, 1.80518),  # 5
        (89.243, d6, None),
        (62.002, 1.46, 1.7847),
        (35.748, 8.67, 1.51112),
        (-73.57, d9, None),
        (58.62, 4.29, 1.741),  # 10
        (-450.663, 6.98, None),
        (-52.901, 1.79, 1.57501),
        (55.615, 6.1, None),
        (-41.768, 5.36, 1.757),
        (-32.06, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4377325A/embodiment-14")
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
