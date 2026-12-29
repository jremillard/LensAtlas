"""US5587837A/table-2: eyepiece, 6 elements, 37.084 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 37.084 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (-21.56765, 7.62, (1.791896, 25.98)),  # 1: stop
    (-27.15108, 0.5595163, None),
    (236.5474, 12.7, (1.723398, 50.62)),
    (-44.69333, 0.5595163, None),
    (-670.814, 12.7, (1.694011, 54.92)),  # 5
    (-47.60189, 3.429, (1.791896, 25.98)),
    (58.77458, 2.238065, None),
    (86.04072, 10.16, (1.723398, 50.62)),
    (-112.6421, 1.398791, None),
    (62.72225, 7.62, (1.723398, 50.62)),  # 10
    (INF, 28.321, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US5587837A/table-2")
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
