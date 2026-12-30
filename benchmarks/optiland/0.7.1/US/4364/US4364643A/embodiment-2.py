"""Camera lens, 7 elements, 1 mm, f/1.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (0.87785, 0.11823, 1.7725),  # 1
    (6.16969, 0.00291, None),
    (0.55216, 0.10121, 1.713),
    (0.89993, 0.03729, None),
    (1.69652, 0.04458, 1.62004),  # 5
    (0.34887, 0.34306, None),
    (-0.34887, 0.02907, 1.78472),
    (138.385, 0.14027, 1.7725),
    (-0.55565, 0.00291, None),
    (-2.74235, 0.10079, 1.883),  # 10
    (-0.68806, 0.00291, None),
    (1.80447, 0.06202, 1.713),
    (-7.56398, 0.70782, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4364643A/embodiment-2")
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
