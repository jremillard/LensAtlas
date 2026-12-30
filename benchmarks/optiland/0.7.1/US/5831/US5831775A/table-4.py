"""Telephoto lens, 9 elements, 105 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (88.8, 4.3, 1.6935),  # 1
    (-5058.143, 7.5, None),
    (33.123, 5.7, 1.6968),
    (85.727, 1.0, None),
    (197.669, 2.0, 1.64831),  # 5
    (28.432, 25.72, None),
    (-29.85, 2.0, 1.62588),
    (-420.0, 7.2, 1.6935),
    (-40.824, 0.1, None),
    (228.247, 4.3, 1.6935),  # 10
    (-73.958, 1.0, None),
    (-92.055, 3.5, 1.80458),
    (-54.068, 12.71, None),
    (-39.156, 2.0, 1.80454),
    (124.976, 1.0, None),  # 15
    (110.0, 5.0, 1.76684),
    (-117.281, 43.625908, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5831775A/table-4")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
