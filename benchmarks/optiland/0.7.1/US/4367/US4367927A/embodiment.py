"""Zoom lens, 9 elements, 1 to 1.925 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d7, d19
    1: (0.722, 0.655, 1.164148),
    2: (0.183, 0.454, 1.397163),
    3: (0.042, 0.052, 1.726362),
}


def rows(d6, d7, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (1.865, 0.05, 1.6583),  # 1
        (0.701, 0.361, None),
        (-5.148, 0.056, 1.7725),
        (1.741, 0.005, None),
        (1.139, 0.183, 1.66998),  # 5
        (-8.879, d6, None),
        (INF, d7, None),
        (2.234, 0.083, 1.6516),
        (-5.963, 0.004, None),
        (1.035, 0.083, 1.618),  # 10
        (5.723, 0.056, None),
        (INF, 0.014, None),
        (0.736, 0.167, 1.58913),
        (-1.598, 0.042, 1.5927),
        (0.807, 0.139, None),  # 15
        (-2.193, 0.042, 1.7495),
        (0.674, 0.072, None),
        (2.81, 0.083, 1.60342),
        (-0.8522, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4367927A/embodiment")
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
