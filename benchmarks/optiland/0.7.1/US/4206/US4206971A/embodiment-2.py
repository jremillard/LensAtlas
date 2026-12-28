"""US4206971A/embodiment-2: camera lens, 5 elements, -125.403 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = -125.403 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (121.015, 4.0, (1.59507, 35.6)),  # 1: stop
    (-100.184, 2.008, None),
    (-118.42, 1.8, (1.79668, 45.4)),
    (35.5, 1.8, None),
    (36.8, 6.0, (1.59507, 35.6)),  # 5
    (-5196.816, 4.575, None),
    (-99.964, 1.5, (1.79668, 45.4)),
    (70.033, 0.2, None),
    (53.938, 9.0, (1.51009, 63.4)),
    (-180.939, -135.4461, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US4206971A/embodiment-2")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == STOP,
        )
    lens.surfaces.add(index=len(ROWS) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


lens = build()
out = {"f": value(lens.paraxial.f2())}
print(json.dumps(out))
