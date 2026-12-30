"""Lithography lens for 248 nm, 1:5, NA 0.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 594.4179  # of the object

ROWS = [  # radius, thickness, index
    (1682.184, 8.0, 1.52113),  # 1
    (167.069, 6.85, None),
    (165.83, 8.0, 1.52113),
    (127.666, 60.0, None),
    (195.942, 24.0, 1.52113),  # 5
    (-218.473, 1.0, None),
    (99.751, 20.0, 1.52113),
    (388.304, 30.0, None),
    (76.621, 20.0, 1.52113),
    (50.484, 40.0, None),  # 10
    (-67.422, 12.0, 1.52113),
    (292.877, 60.0, None),
    (-48.915, 20.0, 1.52113),
    (-67.129, 1.0, None),
    (-387.231, 18.0, 1.52113),  # 15
    (-117.983, 1.0, None),
    (307.379, 16.5, 1.52113),
    (-238.794, 1.0, None),
    (139.999, 18.5, 1.52113),
    (1444.435, 1.0, None),  # 20
    (84.453, 20.0, 1.52113),
    (97.937, 74.88566, None),  # 22
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4891663A/example-5")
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
