"""Tele extender behind the lens, 9 elements, 2 times. Optiland 0.7.1.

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
    (113.281, 1.2, 1.83481),  # 1
    (20.092, 7.8, 1.60342),
    (-61.246, 4.83, None),
    (-108.597, 1.2, 1.788),
    (17.169, 11.2, 1.65412),  # 5
    (-20.317, 1.2, 1.7725),
    (68.558, 1.03, None),
    (45.271, 4.4, 1.69895),
    (-171.695, 1.74, None),
    (-42.269, 1.2, 1.92286),  # 10
    (1788.303, 3.0, None),
    (-256.49, 6.42, 1.65412),
    (-25.133, 0.16, None),
    (-72.143, 1.5, 1.7725),
    (-489.016, 57.69051, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8223436B2/example-7")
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
