"""US5663834A/embodiment-1: eyepiece, 7 elements, 22.05 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 22.05 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (-184.93, 1.7, (1.80518, 25.4)),  # 1: stop
    (31.22, 7.11, (1.58913, 61.2)),
    (-18.73, 28.84, None),
    (73.98, 5.05, (1.58913, 61.2)),
    (-38, 2.0, (1.80518, 25.4)),  # 5
    (-48, 0.5, None),
    (38.56, 4.94, (1.58913, 61.2)),
    (-263.19, 9.05, None),
    (-59.2, 1.5, (1.5168, 64.2)),
    (10.42, 6.01, (1.80518, 25.4)),  # 10
    (13.33, -5.3256, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US5663834A/embodiment-1")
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
