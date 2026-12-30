"""Lithography lens for 248 nm, 1:5, NA 0.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 437.9825  # of the object

ROWS = [  # radius, thickness, index
    (-856.71, 8.0, 1.52113),  # 1
    (195.588, 6.82, None),
    (256.89, 8.0, 1.52113),
    (100.855, 75.5, None),
    (229.819, 24.0, 1.52113),  # 5
    (-156.275, 1.0, None),
    (111.478, 15.0, 1.52113),
    (300.96, 2.75, None),
    (195.798, 17.0, 1.52113),
    (451.07, 3.35, None),  # 10
    (95.355, 42.0, 1.52113),
    (44.98, 15.0, None),
    (-118.441, 12.0, 1.52113),
    (-173.706, 22.0, None),
    (-43.484, 40.0, 1.52113),  # 15
    (-81.052, 4.0, None),
    (-9783.0, 18.0, 1.52113),
    (-117.93, 1.95, None),
    (423.48, 16.5, 1.52113),
    (-270.027, 2.0, None),  # 20
    (170.348, 18.5, 1.52113),
    (329.598, 25.0, None),
    (81.424, 20.0, 1.52113),
    (107.27, 35.47695, None),  # 24
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4891663A/example-4")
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
