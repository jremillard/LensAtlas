"""US1478704A/example-2: eyepiece, 5 elements, 100 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 100 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (-223.1, 6.7, (1.6202, 36.2)),  # 1: stop
    (131.2, 60.0, (1.5163, 64)),
    (-131.2, 0.7, None),
    (283.1, 30.6, (1.5163, 64)),
    (-283.1, 0.7, None),  # 5
    (116.6, 46.6, (1.5163, 64)),
    (-139.2, 6.7, (1.6202, 36.2)),
    (-687.3, 74.9508, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US1478704A/example-2")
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
