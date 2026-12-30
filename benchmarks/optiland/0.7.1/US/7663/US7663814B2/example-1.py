"""Camera lens, 6 elements, 14.03 mm, f/1.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.7  # no value depends on it

ROWS = [  # radius, thickness, index
    (-14.46, 1.8, 1.92286),  # 1
    (-20.738, 0.2, None),
    (16.639, 3.5, 1.883),
    (-2236.506, 0.2, None),
    (7.246, 3.3, 1.883),  # 5
    (12.927, 0.44, None),
    (21.777, 1.45, 1.92286),
    (4.343, 1.53, None),
    (INF, 0.2, None),
    (8.188, 1.73, 1.788),  # 10
    (22.129, 1.58, 1.80518),
    (283.412, 5.24, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7663814B2/example-1")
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
