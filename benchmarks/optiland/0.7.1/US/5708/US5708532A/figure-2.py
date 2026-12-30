"""Double-sided telecentric measuring lens, magnification -0.5. Optiland 0.7.1.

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
DISTANCE = 197.0  # of the object

ROWS = [  # radius, thickness, index
    (163.039, 12.0, 1.4891),  # 1
    (-42.468, 4.0, 1.6072),
    (-219.485, 14.72, None),
    (53.84, 11.4, 1.6413),
    (96.899, 42.58, None),  # 5
    (38.188, 22.78, 1.5848),
    (20.358, 28.07, None),
    (INF, 23.2, None),
    (-15.845, 11.39, 1.5848),
    (-28.247, 13.5, None),  # 10
    (597.046, 5.7, 1.6413),
    (-40.965, 3.1, None),
    (127.464, 2.0, 1.6072),
    (22.14, 9.6, 1.4891),
    (-130.882, 74.13745, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5708532A/figure-2")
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
