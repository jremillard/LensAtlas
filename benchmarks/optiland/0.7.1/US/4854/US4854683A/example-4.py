"""Zoom lens, 7 elements, 39.1 to 67.9 mm, f/3.6 to 6.3. Optiland 0.7.1.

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

POSITIONS = {  # d7, d11, d13
    1: (12.207, 2.318, 9.415605),
    2: (6.236, 18.525, 9.423879),
    3: (1.703, 39.871, 9.438206),
}


def rows(d7, d11, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (13.227, 2.2, 1.8061),  # 1
        (37.667, 0.65, None),
        (-61.808, 0.8, 1.62004),
        (12.451, 5.36, None),
        (30.319, 0.75, 1.80518),  # 5
        (15.406, 3.0, 1.6968),
        (-25.298, d7, None),
        (-49.885, 3.9, 1.57501),
        (-16.184, 2.27, None),
        (-13.88, 1.3, 1.713),  # 10
        (221.31, d11, None),
        (-18601.43, 4.93, 1.744),
        (-57.858, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4854683A/example-4")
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
