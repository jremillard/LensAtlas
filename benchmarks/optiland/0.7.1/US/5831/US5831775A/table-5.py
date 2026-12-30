"""Telephoto lens, 9 elements, 105 mm, f/2.8. Optiland 0.7.1.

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
    (90.4, 4.3, 1.6935),  # 1
    (-3813.438, 5.9, None),
    (33.123, 6.0, 1.6935),
    (85.727, 1.1, None),
    (159.577, 2.0, 1.64831),  # 5
    (27.507, 25.89, None),
    (-29.1, 2.0, 1.62588),
    (-420.0, 7.5, 1.6968),
    (-42.4, 0.1, None),
    (255.0, 4.3, 1.6935),  # 10
    (-65.844, 1.89, None),
    (-92.055, 3.5, 1.80458),
    (-54.837, 12.1, None),
    (-40.908, 2.0, 1.79631),
    (83.322, 1.0, None),  # 15
    (98.0, 6.0, 1.74443),
    (-86.014, 44.83391, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5831775A/table-5")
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
