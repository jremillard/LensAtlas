"""Tele extender behind the lens, 10 elements, 1.98 times. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 1.0  # no value depends on it
DISTANCE = -48.99  # of the object

ROWS = [  # radius, thickness, index
    (87.692, 1.5, 1.883),  # 1
    (25.847, 1.15, None),
    (35.435, 4.5, 1.5927),
    (-76.222, 2.75, None),
    (4295.09, 2.8, 1.84666),  # 5
    (-158.452, 1.5, 1.883),
    (19.452, 5.15, 1.72825),
    (254.19, 5.0, None),
    (-48.885, 1.7, 1.84666),
    (-80.793, 4.46, None),  # 10
    (89.139, 6.26, 1.65412),
    (-30.677, 1.5, 1.84666),
    (5687.213, 1.9, None),
    (-123.647, 5.68, 1.69895),
    (-28.615, 0.15, None),  # 15
    (-118.232, 1.8, 1.883),
    (119.193, 58.60689, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8223436B2/example-6")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["m"] = magnification(lens)
print(json.dumps(out))
