"""US5815317A/table-1: eyepiece, 4 elements, 25 mm. Optiland 0.7.1.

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
    (-121.34, 3.5, (1.6968, 55.6)),  # 1: stop
    (-41.07, 0.7, None),
    (49.3, 8.5, (1.5168, 64.1)),
    (-22.9, 1.2, (1.80518, 25.3)),
    (-139.94, 0.2, None),  # 5
    (27.01, 5.2, (1.7481, 52.3)),
    (INF, 18.7918, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US5815317A/table-1")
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
