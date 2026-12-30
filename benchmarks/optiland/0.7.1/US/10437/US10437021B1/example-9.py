"""Camera lens, 10 elements, 18.6 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.93  # no value depends on it

ROWS = [  # radius, thickness, index
    (-92.68, 0.54, 1.49),  # 1
    (14.47, 5.04, None),
    (-18.82, 6.33, 1.88),
    (-23.76, 0.08, None),
    (31.87, 2.82, 2.0),  # 5
    (2421.59, 0.79, None),
    (20.99, 5.7, 1.95),
    (12.97, 8.03, None),
    (INF, 0.09, None),
    (24.26, 4.37, 1.7),  # 10
    (-14.0, 0.55, 1.85),
    (31.37, 4.78, None),
    (35.34, 4.53, 1.5),
    (-27.65, 0.02, None),
    (-68.42, 2.49, 2.1),  # 15
    (-26.46, 0.06, None),
    (40.74, 5.54, 1.55),
    (-15.17, 0.57, 1.81),
    (195.65, 20.93, None),
    (INF, 1.37, 1.52),  # 20
    (INF, 0.46, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10437021B1/example-9")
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
