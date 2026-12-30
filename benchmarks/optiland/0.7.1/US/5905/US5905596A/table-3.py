"""Telecentric projection lens for liquid crystal panels, f = 100.3 mm, F/3.8. Optiland 0.7.1.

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

POSITIONS = {  # d13, d17
    1: (36.579, 46.249),
    2: (38.619, 50.173),
    3: (43.347, 59.266),
}


def rows(d13, d17):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (63.727, 6.0, 1.48749),  # 1
        (30.261, 19.962, None),
        (1306.9, 6.0, 1.48749),
        (53.512, 4.168, None),
        (268.04, 4.782, 1.80518),  # 5
        (-140.67, 21.328, None),
        (-9366.4, 9.613, 1.67003),
        (-46.582, 0.795, None),
        (-60.534, 2.75, 1.68893),
        (79.523, 11.38, 1.62041),  # 10
        (-67.404, 0.5, None),
        (52.593, 10.0, 1.80518),
        (47.367, d13, None),
        (-494.1, 4.0, 1.80514),
        (95.26, 6.618, None),  # 15
        (-341.97, 5.802, 1.62041),
        (-93.753, d17, None),
        (171.38, 16.294, 1.72342),
        (-211.78, 9.25, None),
        (INF, 63.715, 1.51633),  # 20
        (INF, 6.539797, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5905596A/table-3")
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
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
