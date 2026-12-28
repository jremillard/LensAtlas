"""US5877900A/table-1: eyepiece, 5 elements, 25 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 25 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (211.85, 4.5, (1.79631, 40.9)),  # 1: stop
    (-38.49, 6.2, None),
    (-22.09, 2.0, (1.80518, 25.4)),
    (45.69, 6.5, (1.5168, 64.1)),
    (-33.56, 0.2, None),  # 5
    (85.17, 4.5, (1.713, 53.9)),
    (-51.09, 0.2, None),
    (32.31, 4.5, (1.7481, 52.3)),
    (303.97, 18.9963, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US5877900A/table-1")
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
