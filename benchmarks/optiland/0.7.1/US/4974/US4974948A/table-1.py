"""Reproduction lens, 7 elements, 39.149 to 40.721 mm, f/4. Optiland 0.7.1.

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

POSITIONS = {  # d11, d13
    1: (2.05, 19.52138),
    2: (4.92, 18.23623),
    3: (7.81, 17.26816),
}


def rows(d11, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (22.28, 3.29, 1.8044),  # 1
        (52.26, 0.1, None),
        (13.14, 4.7, 1.79952),
        (39.37, 1.1, 1.80518),
        (8.69, 11.14, None),  # 5
        (-9.41, 1.7, 1.80518),
        (-13.36, 0.2, None),
        (-44.38, 3.52, 1.6968),
        (-14.9, 0.1, None),
        (41.2, 4.0, 1.6968),  # 10
        (42.56, d11, None),
        (-391.39, 2.5, 1.713),
        (-76.59, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4974948A/table-1")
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
