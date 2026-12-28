"""US6692163B2/embodiment-1: eyepiece, 4 elements, 49.98 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 49.98 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 80.0, (1.51633, 64.15)),  # 1: stop
    (INF, 8.403, None),
    (85.633, 2.0, (1.80518, 25.42)),
    (23.923, 6.6, (1.7725, 49.6)),
    (-82.005, 3.64, None),  # 5
    (15.922, 6.1, (1.713, 53.87)),
    (48.005, 1.96, None),
    (131.75, 1.0, (1.58913, 61.14)),
    (11.325, 28.4919, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US6692163B2/embodiment-1")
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
