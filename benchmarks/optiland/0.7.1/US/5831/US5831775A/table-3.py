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
    (-4656.7, 7.7, None),
    (33.123, 6.0, 1.6968),
    (85.727, 0.7, None),
    (169.57, 2.0, 1.64831),  # 5
    (27.675, 24.72, None),
    (-29.1, 2.0, 1.62588),
    (-420.0, 7.5, 1.6935),
    (-42.409, 0.1, None),
    (258.0, 4.3, 1.6935),  # 10
    (-65.233, 1.93, None),
    (-92.055, 3.5, 1.80458),
    (-56.029, 12.96, None),
    (-41.9, 2.0, 1.79631),
    (83.322, 1.0, None),  # 15
    (105.0, 5.0, 1.76684),
    (-89.469, 43.983275, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5831775A/table-3")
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
