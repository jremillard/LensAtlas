"""Double-sided telecentric measuring lens, magnification -0.25. Optiland 0.7.1.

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
DISTANCE = 294.0  # of the object

ROWS = [  # radius, thickness, index
    (243.547, 17.0, 1.4996),  # 1
    (-88.326, 8.6, 1.6072),
    (-342.441, 82.4, None),
    (72.157, 12.0, 1.6413),
    (78.537, 163.7, None),  # 5
    (47.746, 22.8, 1.5848),
    (29.641, 4.75, None),
    (INF, 23.2, None),
    (-15.845, 11.39, 1.5848),
    (-28.247, 13.5, None),  # 10
    (597.046, 5.7, 1.6413),
    (-40.965, 3.1, None),
    (127.464, 2.0, 1.6072),
    (22.14, 9.6, 1.4891),
    (-130.882, 86.40875, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5708532A/figure-3")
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
print(json.dumps(out))
