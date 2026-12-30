"""Lithography lens, two times smaller, 100 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (60.0, 1.9, 1.54697),  # 1
    (34.7, 8.5, 1.58258),
    (148.0, 0.1, None),
    (57.0, 4.1, 1.58258),
    (113.0, 0.1, None),  # 5
    (38.7, 10.0, 1.58258),
    (337.0, 5.7, 1.54697),
    (21.0, 24.1, None),
    (-24.2, 3.0, 1.57114),
    (-53.4, 13.0, 1.58258),  # 10
    (-18.0, 3.1, 1.54697),
    (-45.2, 0.1, None),
    (-270.0, 4.3, 1.58258),
    (-56.7, 0.1, None),
    (-470.0, 3.9, 1.58258),  # 15
    (-97.0, 95.5243, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5159496A/embodiment-10")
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
