"""US5751495A/table-1: eyepiece, 6 elements, 10 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 10 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (8657.1, 2.7, (1.62, 60.1)),  # 1: stop
    (-14.6, 0.1, None),
    (39.9, 0.6, (1.805, 25.5)),
    (14.6, 4.1, (1.713, 53.9)),
    (-27.5, 0.1, None),  # 5
    (11.6, 5.2, (1.62, 60.1)),
    (-29.1, 0.9, (1.805, 25.5)),
    (29.1, 1.1, None),
    (-63.3, 0.6, (1.62, 60.1)),
    (18.4, 2.1904, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US5751495A/table-1")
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
