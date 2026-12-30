"""Camera lens, 10 elements, 100 mm, f/1.4. Optiland 0.7.1.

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

ROWS = [  # radius, thickness, index
    (140.82, 8.95, 1.618),  # 1
    (-861.97, 0.18, None),
    (107.84, 6.64, 1.713),
    (315.7, 0.18, None),
    (57.86, 14.63, 1.7725),  # 5
    (479.16, 0.61, None),
    (869.28, 2.44, 1.7552),
    (47.09, 10.21, None),
    (-168.24, 4.88, 1.84666),
    (-78.24, 2.44, 1.57957),  # 10
    (51.08, 26.44, None),
    (-40.54, 2.44, 1.80518),
    (-673.57, 9.76, 1.83481),
    (-53.79, 0.18, None),
    (4222.89, 5.29, 1.7725),  # 15
    (-82.79, 0.18, None),
    (66.05, 5.05, 1.618),
    (218.3, 52.049849, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4852984A/example-5")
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
