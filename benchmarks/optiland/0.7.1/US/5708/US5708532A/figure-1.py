"""Double-sided telecentric measuring lens, magnification -1. Optiland 0.7.1.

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
DISTANCE = 74.0  # of the object

ROWS = [  # radius, thickness, index
    (130.882, 9.6, 1.4891),  # 1
    (-22.14, 2.0, 1.6072),
    (-127.464, 3.1, None),
    (40.965, 5.7, 1.6413),
    (-597.046, 13.5, None),  # 5
    (28.247, 11.39, 1.5848),
    (15.845, 23.2, None),
    (INF, 23.2, None),
    (-15.845, 11.39, 1.5848),
    (-28.247, 13.5, None),  # 10
    (597.046, 5.7, 1.6413),
    (-40.965, 3.1, None),
    (127.464, 2.0, 1.6072),
    (22.14, 9.6, 1.4891),
    (-130.882, 73.48446, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5708532A/figure-1")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
out["object_image_distance"] = None  # this program cannot calculate it
print(json.dumps(out))
