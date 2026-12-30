"""Telephoto lens, 14 elements, 392.827 mm, f/5.7. Optiland 0.7.1.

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
    (147.271, 9.0, 1.497),  # 1
    (-257.073, 1.0, None),
    (132.92, 6.2, 1.48749),
    (1729.109, 2.5, None),
    (-374.465, 3.7, 1.8061),  # 5
    (217.881, 52.5, None),
    (73.568, 6.0, 1.497),
    (368.905, 0.3, None),
    (60.726, 3.5, 1.60311),
    (47.463, 27.5, None),  # 10
    (288.244, 2.6, 1.80518),
    (-495.014, 2.0, 1.6968),
    (81.933, 35.0, None),
    (56.687, 1.7, 1.84666),
    (32.492, 6.0, 1.51742),  # 15
    (-497.199, 7.0, None),
    (83.429, 3.5, 1.84666),
    (-117.934, 1.5, 1.6968),
    (32.158, 4.7, None),
    (-60.919, 1.5, 1.7725),  # 20
    (155.422, 2.0, None),
    (64.259, 8.5, 1.6968),
    (-34.613, 1.8, 1.834),
    (-81.893, 109.787706, None),  # 24
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6618197B1/example-4")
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
