"""Zoom lens, 9 elements, 51.5 to 97.5 mm, f/4.6. Optiland 0.7.1.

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

POSITIONS = {  # d4, d10, d16, d18
    1: (3.5, 9.5, 16.423, 36.401786),
    2: (12.757, 5.5, 13.278, 43.545582),
    3: (25.974, 2.5, 1.5, 58.323644),
}


def rows(d4, d10, d16, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (42.564, 1.2, 1.84666),  # 1
        (31.119, 1.0, None),
        (31.014, 4.3, 1.618),
        (-3791.468, d4, None),
        (-36.614, 1.0, 1.6228),  # 5
        (110.197, 1.2, None),
        (-37.774, 1.0, 1.6228),
        (28.598, 0.2, None),
        (29.062, 1.8, 1.80518),
        (103.55, d10, None),  # 10
        (901.745, 2.2, 1.618),
        (-33.503, 0.1, None),
        (52.12, 4.5, 1.618),
        (-22.966, 0.5, None),
        (-20.938, 1.2, 1.84666),  # 15
        (-36.152, d16, None),
        (52.308, 2.0, 1.4952),
        (26.118, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4673258A/embodiment-14")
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
