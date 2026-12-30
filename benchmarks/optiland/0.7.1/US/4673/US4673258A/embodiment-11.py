"""Zoom lens, 9 elements, 76.5 to 147 mm, f/4.6. Optiland 0.7.1.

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

POSITIONS = {  # d4, d8, d14, d17
    1: (4.3, 19.772, 19.034, 36.939163),
    2: (17.34, 13.25, 12.517, 49.978559),
    3: (39.106, 2.5, 1.5, 71.749327),
}


def rows(d4, d8, d14, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (60.307, 1.8, 1.80518),  # 1
        (40.244, 1.0, None),
        (42.411, 4.5, 1.6968),
        (1330.051, d4, None),
        (-39.29, 1.4, 1.618),  # 5
        (107.215, 1.061, None),
        (-1030.577, 2.5, 1.80518),
        (-98.485, d8, None),
        (-159.213, 2.5, 1.618),
        (-44.606, 0.12, None),  # 10
        (75.214, 4.3, 1.62041),
        (-28.81, 0.7, None),
        (-27.028, 1.2, 1.84666),
        (-52.076, d14, None),
        (-139.636, 3.3, 1.80518),  # 15
        (-31.626, 1.8, 1.66892),
        (39.183, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4673258A/embodiment-11")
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
